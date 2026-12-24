from datetime import date, timedelta

import db


def add_item(client, name="卵", quantity="2", unit="個", expiry_date="2031-01-15"):
    return client.post(
        "/pantry/add",
        data={"name": name, "quantity": quantity, "unit": unit, "expiry_date": expiry_date},
    )


def test_add_item(new_user):
    alice = new_user("alice")

    response = add_item(alice)

    assert response.status_code == 302
    items = db.fetch_pantry_items(alice.user_id)
    assert [(i["name"], i["quantity"], i["unit"], i["expiry_date"]) for i in items] == [
        ("卵", 2, "個", "2031-01-15")
    ]
    assert "卵" in alice.get("/pantry").get_data(as_text=True)


def test_adding_the_same_name_again_adds_to_the_quantity(new_user):
    alice = new_user("alice")

    add_item(alice, quantity="2")
    add_item(alice, quantity="3")

    items = db.fetch_pantry_items(alice.user_id)
    assert len(items) == 1
    assert items[0]["quantity"] == 5


def test_add_ignores_a_non_numeric_quantity(new_user):
    alice = new_user("alice")

    add_item(alice, quantity="たくさん")

    assert db.fetch_pantry_items(alice.user_id) == []


def test_update_item(new_user):
    alice = new_user("alice")
    add_item(alice)
    item_id = db.fetch_pantry_items(alice.user_id)[0]["id"]

    alice.post(
        f"/pantry/update/{item_id}",
        data={"name": "鶏卵", "quantity": "10", "unit": "個", "expiry_date": ""},
    )

    item = db.fetch_pantry_items(alice.user_id)[0]
    assert (item["name"], item["quantity"], item["expiry_date"]) == ("鶏卵", 10, None)


def test_delete_item(new_user):
    alice = new_user("alice")
    add_item(alice)
    item_id = db.fetch_pantry_items(alice.user_id)[0]["id"]

    assert alice.get(f"/pantry/delete/{item_id}").status_code == 405
    assert len(db.fetch_pantry_items(alice.user_id)) == 1

    assert alice.post(f"/pantry/delete/{item_id}").status_code == 302
    assert db.fetch_pantry_items(alice.user_id) == []


def test_mobile_add_and_delete(new_user):
    alice = new_user("alice")

    alice.post("/m/pantry/add", data={"name": "牛乳", "quantity": "1", "unit": "本"})
    item = db.fetch_pantry_items(alice.user_id)[0]
    assert (item["name"], item["quantity"], item["unit"]) == ("牛乳", 1, "本")

    alice.post(f"/m/pantry/delete/{item['id']}")
    assert db.fetch_pantry_items(alice.user_id) == []


def test_another_user_cannot_delete_or_change_my_item(new_user):
    alice = new_user("alice")
    bob = new_user("bob")
    add_item(alice)
    before = db.fetch_pantry_items(alice.user_id)
    item_id = before[0]["id"]

    bob.post(f"/pantry/delete/{item_id}")
    bob.post(f"/m/pantry/delete/{item_id}")
    bob.post(
        f"/pantry/update/{item_id}",
        data={"name": "bobのもの", "quantity": "99", "unit": "kg", "expiry_date": ""},
    )

    assert db.fetch_pantry_items(alice.user_id) == before
    assert db.fetch_pantry_items(bob.user_id) == []


def test_another_user_cannot_see_my_items(new_user):
    alice = new_user("alice")
    bob = new_user("bob")
    add_item(alice, name="アリスの牛乳", expiry_date="2020-01-01")

    for path in ("/pantry", "/m/pantry", "/home", "/notifications", "/m/notifications"):
        assert "アリスの牛乳" in alice.get(path).get_data(as_text=True), path
        assert "アリスの牛乳" not in bob.get(path).get_data(as_text=True), path
    assert bob.get("/api/mobile/pantry").get_json() == {"ok": True, "items": []}


def test_same_name_is_kept_separately_per_user(new_user):
    alice = new_user("alice")
    bob = new_user("bob")

    add_item(alice, quantity="2")
    add_item(bob, quantity="7")

    assert db.fetch_pantry_items(alice.user_id)[0]["quantity"] == 2
    assert db.fetch_pantry_items(bob.user_id)[0]["quantity"] == 7


def test_logged_out_requests_change_nothing(client, new_user):
    alice = new_user("alice")
    add_item(alice)
    item_id = db.fetch_pantry_items(alice.user_id)[0]["id"]

    assert client.post(f"/pantry/delete/{item_id}").headers["Location"] == "/auth"
    assert client.post("/pantry/add", data={"name": "卵", "quantity": "1", "unit": "個"}).status_code == 302
    assert client.get("/api/mobile/pantry").status_code == 401

    assert db.fetch_pantry_items(alice.user_id)[0]["quantity"] == 2


def test_expiry_within_seven_days_shows_up_in_notifications(new_user):
    from datetime import date, timedelta

    alice = new_user("alice")
    add_item(alice, name="期限が近い豆腐", expiry_date=(date.today() + timedelta(days=3)).isoformat())
    add_item(alice, name="期限が遠い味噌", expiry_date=(date.today() + timedelta(days=30)).isoformat())

    page = alice.get("/notifications").get_data(as_text=True)

    assert "期限が近い豆腐" in page
    assert "期限が遠い味噌" not in page
