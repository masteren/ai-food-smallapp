import base64
import hashlib
import io
from datetime import date

import app as fridge
import db

IMAGE = b"\xff\xd8\xff\xe0 stands in for a jpeg"

RECOGNIZED = [
    {"name": "卵", "name_ja": "卵", "name_en": "egg", "quantity": 6.0, "confidence": 0.93, "unit": "個"},
    {"name": "牛乳", "name_ja": "牛乳", "name_en": "milk", "quantity": 1.0, "confidence": 0.8, "unit": "本"},
]


def upload(client, path="/api/vision/ingredients", data=IMAGE, filename="photo.jpg", headers=None):
    return client.post(
        path,
        data={"image": (io.BytesIO(data), filename, "image/jpeg")},
        content_type="multipart/form-data",
        headers=headers or {},
    )


def test_items_come_from_the_model_response(new_user, fake_openai):
    alice = new_user("alice")

    response = upload(alice)

    assert response.status_code == 200
    assert response.headers["X-Cache-Status"] == "Live"
    # The entry with an empty name in the fake response is dropped.
    assert response.get_json() == {"ingredients": RECOGNIZED}
    assert [log["items_count"] for log in db.fetch_recognition_logs(alice.user_id, limit=100)] == [2]


def test_the_uploaded_image_is_what_gets_sent(new_user, fake_openai):
    upload(new_user("alice"))

    assert len(fake_openai.calls) == 1
    call = fake_openai.calls[0]
    assert call["model"] == "gpt-6-luna"
    image_part = call["input"][0]["content"][1]
    prefix = "data:image/jpeg;base64,"
    assert image_part["image_url"].startswith(prefix)
    assert base64.b64decode(image_part["image_url"][len(prefix):]) == IMAGE


def test_sample_images_reuse_the_saved_result(new_user, fake_openai):
    alice = new_user("alice")
    upload(alice)

    again = upload(alice, headers={"X-Demo-Image": "1"})

    assert again.headers["X-Cache-Status"] == "Cached"
    assert "X-Cache-Fallback" not in again.headers
    assert again.get_json() == {"ingredients": RECOGNIZED}
    assert len(fake_openai.calls) == 1


def test_api_failure_falls_back_to_the_saved_result(new_user, fake_openai):
    alice = new_user("alice")
    upload(alice)
    fake_openai.error = RuntimeError("upstream is down")

    again = upload(alice)

    assert again.status_code == 200
    assert again.headers["X-Cache-Status"] == "Cached"
    assert again.headers["X-Cache-Fallback"] == "1"
    assert again.get_json() == {"ingredients": RECOGNIZED}


def test_api_failure_without_a_saved_result(new_user, fake_openai):
    alice = new_user("alice")
    fake_openai.error = RuntimeError("upstream is down")

    response = upload(alice)

    assert response.status_code == 502
    assert response.get_json()["error"] == "vision_error"
    assert db.fetch_recognition_logs(alice.user_id, limit=100) == []
    assert db.fetch_pantry_items(alice.user_id) == []


def test_timeout(new_user, fake_openai):
    fake_openai.error = type("APITimeoutError", (Exception,), {})("too slow")

    response = upload(new_user("alice"))

    assert response.status_code == 504
    assert response.get_json()["error"] == "timeout"


def test_reply_that_is_not_json(new_user, fake_openai):
    fake_openai.output_text = "卵と牛乳が見えます。"

    response = upload(new_user("alice"))

    assert response.status_code == 502
    assert response.get_json()["error"] == "non_json_response"


def test_without_an_api_key(new_user):
    response = upload(new_user("alice"))

    assert response.status_code == 500
    assert response.get_json()["error"] == "missing_api_key"


def test_demo_only_never_calls_the_api(new_user, fake_openai, monkeypatch):
    alice = new_user("alice")
    monkeypatch.setattr(fridge, "DEMO_ONLY", True)

    desktop = upload(alice)
    mobile = upload(alice, path="/api/recognize")

    assert (desktop.status_code, desktop.get_json()) == (403, {"error": "demo_only"})
    assert (mobile.status_code, mobile.get_json()) == (403, {"ok": False, "error": "demo_only"})
    assert fake_openai.calls == []


def test_missing_and_empty_image(new_user, fake_openai):
    alice = new_user("alice")

    missing = alice.post("/api/vision/ingredients", data={}, content_type="multipart/form-data")
    empty = upload(alice, data=b"")

    assert (missing.status_code, missing.get_json()) == (400, {"error": "missing_image"})
    assert (empty.status_code, empty.get_json()) == (400, {"error": "empty_image"})
    assert fake_openai.calls == []


def test_image_over_10mb_is_rejected(new_user, fake_openai):
    response = upload(new_user("alice"), data=b"x" * (10 * 1024 * 1024 + 1))

    assert response.status_code == 413
    assert fake_openai.calls == []


def test_recognition_needs_login(client, fake_openai):
    for path in ("/api/vision/ingredients", "/api/recognize"):
        assert upload(client, path=path).status_code == 302
    assert client.post("/api/vision/save", json={"ingredients": [{"name": "卵"}]}).status_code == 302
    assert client.post("/api/mobile/pantry/save", json={"items": [{"name": "卵"}]}).status_code == 302

    assert fake_openai.calls == []


def test_save_adds_the_edited_rows_to_my_pantry(new_user):
    alice = new_user("alice")
    bob = new_user("bob")

    response = alice.post(
        "/api/vision/save",
        json={
            "ingredients": [
                {"name": "卵", "quantity": "6", "unit": "個"},
                {"name": "牛乳", "quantity": "たくさん", "unit": ""},
                {"name": "   "},
                "卵",
            ]
        },
    )

    assert response.get_json() == {"saved": 2}
    today = date.today().isoformat()
    saved = {i["name"]: (i["quantity"], i["unit"], i["expiry_date"]) for i in db.fetch_pantry_items(alice.user_id)}
    assert saved == {"卵": (6, "個", today), "牛乳": (1, "個", today)}
    assert db.fetch_pantry_items(bob.user_id) == []


def test_save_rejects_a_payload_that_is_not_a_list(new_user):
    alice = new_user("alice")

    response = alice.post("/api/vision/save", json={"ingredients": "卵"})

    assert (response.status_code, response.get_json()) == (400, {"error": "invalid_payload"})


def test_mobile_recognize(new_user, fake_openai):
    response = upload(new_user("alice"), path="/api/recognize")

    assert response.get_json() == {
        "ok": True,
        "sha256": hashlib.sha256(IMAGE).hexdigest(),
        "items": [
            {"name": "卵", "name_ja": "卵", "confidence": 0.93},
            {"name": "牛乳", "name_ja": "牛乳", "confidence": 0.8},
        ],
    }


def test_mobile_recognize_without_an_api_key_answers_with_marked_dummy_items(new_user):
    response = upload(new_user("alice"), path="/api/recognize", filename="egg_and_tomato.jpg")

    data = response.get_json()
    assert data["mock"] is True
    assert [item["name"] for item in data["items"]] == ["卵", "トマト"]


def test_mobile_save(new_user):
    alice = new_user("alice")

    response = alice.post(
        "/api/mobile/pantry/save",
        json={"items": [{"name": "egg", "name_ja": "卵", "confidence": 0.9}, {"name": ""}]},
    )

    assert response.get_json() == {"ok": True, "saved": 1}
    item = db.fetch_pantry_items(alice.user_id)[0]
    assert (item["name"], item["quantity"], item["unit"]) == ("卵", 1, "個")
    assert [log["items_count"] for log in db.fetch_recognition_logs(alice.user_id, limit=100)] == [1]
