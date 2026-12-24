import re
import runpy

import pytest
from flask import Flask

import db
from conftest import APP_DIR, PASSWORD

SCRIPT = "<script>alert(1)</script>"
ESCAPED_SCRIPT = "&lt;script&gt;alert(1)&lt;/script&gt;"
ATTRIBUTE_BREAKOUT = '"><img src=x onerror=alert(1)>'


def recipe_id(title):
    return next(r["id"] for r in db.fetch_recipes() if r["title"] == title)


@pytest.mark.parametrize("path", ["/pantry", "/home", "/notifications", "/m/pantry", "/m/notifications"])
def test_pantry_names_are_escaped(new_user, path):
    alice = new_user("alice")
    # A past date puts the items on the home page and in the notifications as well.
    for name in (SCRIPT, ATTRIBUTE_BREAKOUT):
        db.upsert_pantry_item(alice.user_id, name, 1, "個", "2020-01-01")

    page = alice.get(path).get_data(as_text=True)

    assert ESCAPED_SCRIPT in page
    assert SCRIPT not in page
    assert "<img src=x" not in page


def test_pantry_unit_is_escaped(new_user):
    alice = new_user("alice")
    db.upsert_pantry_item(alice.user_id, "卵", 1, ATTRIBUTE_BREAKOUT, None)

    for path in ("/pantry", "/m/pantry"):
        assert "<img src=x" not in alice.get(path).get_data(as_text=True)


@pytest.mark.parametrize("path", ["/search", "/m/search"])
def test_search_query_is_escaped(demo_client, path):
    page = demo_client.get(path, query_string={"q": SCRIPT}).get_data(as_text=True)

    assert SCRIPT not in page

    page = demo_client.get(path, query_string={"q": ATTRIBUTE_BREAKOUT}).get_data(as_text=True)

    assert "<img src=x" not in page


@pytest.mark.parametrize("prefix", ["", "/m"])
def test_edited_recipe_text_is_escaped(seeded, new_user, prefix):
    alice = new_user("alice")
    oyakodon = recipe_id("親子丼")
    alice.post(
        f"/recipes/{oyakodon}/edit",
        data={
            "ingredients_text": f"{SCRIPT} | 1 | 個 | {SCRIPT}\n</textarea>{SCRIPT} | 1 | 個",
            "steps_text": f"{SCRIPT}\n</textarea>{SCRIPT}",
        },
    )

    for query in ("", "?edit=1"):
        page = alice.get(f"{prefix}/recipes/{oyakodon}{query}").get_data(as_text=True)
        assert ESCAPED_SCRIPT in page
        assert SCRIPT not in page


def test_recipe_edit_error_is_escaped(seeded, new_user):
    alice = new_user("alice")

    response = alice.post(
        f"/recipes/{recipe_id('親子丼')}/edit",
        data={"ingredients_text": SCRIPT, "steps_text": SCRIPT},
    )

    assert SCRIPT not in response.get_data(as_text=True)


def test_templates_and_scripts_do_not_build_html_from_strings():
    forbidden = re.compile(r"innerHTML|outerHTML|insertAdjacentHTML|document\.write|\|\s*safe\b|autoescape")
    files = [*APP_DIR.glob("templates/**/*.html"), *APP_DIR.glob("static/*.js")]
    assert len(files) > 20

    hits = [
        f"{path.relative_to(APP_DIR)}:{number}"
        for path in files
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1)
        if forbidden.search(line)
    ]

    assert hits == []


CROSS_SITE_HEADERS = [
    {"Sec-Fetch-Site": "cross-site"},
    {"Sec-Fetch-Site": "same-site"},
    {"Origin": "https://evil.example"},
    {"Origin": "null"},
]
SAME_SITE_HEADERS = [
    {},  # the Android app and curl send neither header
    {"Sec-Fetch-Site": "same-origin"},
    {"Sec-Fetch-Site": "none"},
    {"Origin": "http://localhost"},
    {"Origin": "https://fridge.masteren.cloud", "X-Forwarded-Host": "fridge.masteren.cloud"},
]


@pytest.mark.parametrize("headers", CROSS_SITE_HEADERS)
def test_cross_site_form_posts_are_rejected(new_user, headers):
    alice = new_user("alice")
    db.upsert_pantry_item(alice.user_id, "卵", 2, "個")
    item_id = db.fetch_pantry_items(alice.user_id)[0]["id"]

    added = alice.post("/pantry/add", data={"name": "牛乳", "quantity": "1", "unit": "本"}, headers=headers)
    deleted = alice.post(f"/pantry/delete/{item_id}", headers=headers)

    assert (added.status_code, deleted.status_code) == (403, 403)
    assert [item["name"] for item in db.fetch_pantry_items(alice.user_id)] == ["卵"]


@pytest.mark.parametrize("headers", CROSS_SITE_HEADERS)
def test_cross_site_api_calls_are_rejected_with_json(new_user, headers):
    alice = new_user("alice")

    for path, body in (
        ("/api/vision/save", {"ingredients": [{"name": "卵"}]}),
        ("/api/mobile/pantry/save", {"items": [{"name": "卵"}]}),
    ):
        response = alice.post(path, json=body, headers=headers)
        assert response.status_code == 403
        assert response.get_json() == {"ok": False, "error": "cross_site_request"}

    assert db.fetch_pantry_items(alice.user_id) == []


@pytest.mark.parametrize("headers", CROSS_SITE_HEADERS)
def test_cross_site_login_is_rejected(client, new_user, headers):
    new_user("alice")

    response = client.post("/login", data={"login_username": "alice", "login_password": PASSWORD}, headers=headers)

    assert response.status_code == 403
    assert client.get("/pantry").status_code == 302


@pytest.mark.parametrize("headers", SAME_SITE_HEADERS)
def test_own_pages_and_clients_without_browser_headers_can_post(new_user, headers):
    alice = new_user("alice")

    form = alice.post("/pantry/add", data={"name": "牛乳", "quantity": "1", "unit": "本"}, headers=headers)
    api = alice.post("/api/mobile/pantry/save", json={"items": [{"name": "卵"}]}, headers=headers)

    assert form.status_code == 302
    assert api.get_json() == {"ok": True, "saved": 1}
    assert sorted(item["name"] for item in db.fetch_pantry_items(alice.user_id)) == ["卵", "牛乳"]


def test_links_from_other_sites_still_open_pages(client):
    assert client.get("/auth", headers={"Sec-Fetch-Site": "cross-site"}).status_code == 200


def test_session_cookie_flags(client, new_user):
    new_user("alice")

    response = client.post("/login", data={"login_username": "alice", "login_password": PASSWORD})

    cookie = response.headers["Set-Cookie"]
    assert "HttpOnly" in cookie
    assert "SameSite=Lax" in cookie


def test_recipe_edit_and_cook_need_login(client, seeded):
    oyakodon = recipe_id("親子丼")
    before = db.fetch_recipe_by_id(oyakodon)
    demo_id = db.get_user_by_username("demo")["id"]
    cooked_before = db.fetch_cooking_log_count(demo_id)

    for prefix, login in (("", "/auth"), ("/m", "/m/login")):
        edit = client.post(
            f"{prefix}/recipes/{oyakodon}/edit",
            data={"ingredients_text": "水 | 1 | L", "steps_text": "飲む"},
        )
        cook = client.post(f"{prefix}/recipes/{oyakodon}/cook")
        assert edit.headers["Location"] == login
        assert cook.headers["Location"] == login

    assert db.fetch_recipe_by_id(oyakodon) == before
    assert db.fetch_cooking_log_count(demo_id) == cooked_before


@pytest.mark.parametrize("value, expected", [(None, False), ("0", False), ("1", True)])
def test_debugger_is_on_only_when_flask_debug_is_1(monkeypatch, value, expected):
    run_calls = []
    monkeypatch.setattr(Flask, "run", lambda self, **kwargs: run_calls.append(kwargs))
    if value is None:
        monkeypatch.delenv("FLASK_DEBUG", raising=False)
    else:
        monkeypatch.setenv("FLASK_DEBUG", value)

    runpy.run_path(str(APP_DIR / "app.py"), run_name="__main__")

    assert run_calls == [{"debug": expected}]
