import pytest

import db
from conftest import PASSWORD

DESKTOP_PAGES = [
    "/home",
    "/dashboard",
    "/vision",
    "/pantry",
    "/recipes",
    "/search?q=カレー",
    "/recently-used",
    "/nutrition",
    "/notifications",
]
MOBILE_PAGES = [
    "/m/home",
    "/m/scan",
    "/m/pantry",
    "/m/dashboard",
    "/m/recipes",
    "/m/search?q=カレー",
    "/m/recently-used",
    "/m/nutrition",
    "/m/notifications",
]


def test_register_logs_in_and_stores_only_a_hash(client):
    response = client.post("/register", data={"username": "alice", "password": PASSWORD})

    assert response.status_code == 302
    assert response.headers["Location"] == "/dashboard"
    user = db.get_user_by_username("alice")
    assert user["password_hash"].startswith("pbkdf2:sha256")
    assert PASSWORD not in user["password_hash"]
    assert client.get("/pantry").status_code == 200


@pytest.mark.parametrize(
    "password",
    ["Short-1a", "alllowercase-123", "ALLUPPERCASE-123", "NoDigits-abcdef", "NoSymbol123abc"],
)
def test_register_rejects_weak_passwords(client, password):
    response = client.post("/register", data={"username": "alice", "password": password})

    assert response.status_code == 200
    assert "10文字以上" in response.get_data(as_text=True)
    assert db.get_user_by_username("alice") is None


def test_register_rejects_a_taken_username(client, new_user):
    new_user("alice")

    response = client.post("/register", data={"username": "alice", "password": PASSWORD})

    assert "既に使われています" in response.get_data(as_text=True)


def test_login_with_correct_and_wrong_password(client, new_user):
    new_user("alice")

    wrong = client.post("/login", data={"login_username": "alice", "login_password": "Wrong-Pass-123"})
    assert wrong.status_code == 200
    assert "ユーザー名またはパスワードが違います" in wrong.get_data(as_text=True)
    assert client.get("/pantry").status_code == 302

    right = client.post("/login", data={"login_username": "alice", "login_password": PASSWORD})
    assert right.status_code == 302
    assert right.headers["Location"] == "/dashboard"
    assert client.get("/pantry").status_code == 200


def test_logout_ends_the_session(new_user):
    alice = new_user("alice")

    alice.get("/logout")

    assert alice.get("/pantry").status_code == 302


def test_mobile_login_form(client, new_user):
    new_user("alice")

    wrong = client.post("/m/login", data={"login_username": "alice", "login_password": "nope"})
    assert "ユーザー名またはパスワードが違います" in wrong.get_data(as_text=True)

    right = client.post("/m/login", data={"login_username": "alice", "login_password": PASSWORD})
    assert right.headers["Location"] == "/m/home"


def test_mobile_api_login_answers_in_json(client, new_user):
    alice_id = new_user("alice").user_id

    assert client.post("/api/mobile/login", json={}).status_code == 400
    assert client.post("/api/mobile/login", json={"username": "alice", "password": "nope"}).status_code == 401

    response = client.post("/api/mobile/login", json={"username": "alice", "password": PASSWORD})
    assert response.get_json() == {"ok": True, "user": {"id": alice_id, "username": "alice"}}
    assert client.get("/api/mobile/pantry").get_json() == {"ok": True, "items": []}

    client.post("/api/mobile/logout")
    assert client.get("/api/mobile/pantry").status_code == 401


@pytest.mark.parametrize("path", DESKTOP_PAGES)
def test_desktop_pages_need_login(client, path):
    response = client.get(path)

    assert response.status_code == 302
    assert response.headers["Location"] == "/auth"


@pytest.mark.parametrize("path", MOBILE_PAGES)
def test_mobile_pages_need_login(client, path):
    response = client.get(path)

    assert response.status_code == 302
    assert response.headers["Location"] == "/m/login"


@pytest.mark.parametrize(
    "path",
    ["/", "/m", "/auth", "/m/login", "/forgot-password"]
    + DESKTOP_PAGES
    + MOBILE_PAGES
    + ["/vision?demo=1", "/nutrition?demo=1", "/recipes?view=all&filter=quick&goal=low_fat", "/search"],
)
def test_every_page_renders(client, demo_client, path):
    visitor = client if path == "/m/login" else demo_client

    response = visitor.get(path)

    assert response.status_code == 200
    assert "</html>" in response.get_data(as_text=True)


def test_demo_account_shown_on_the_login_page_can_log_in(client, seeded):
    login_page = client.get("/auth").get_data(as_text=True)
    assert "demo" in login_page and "PantryDemo!2026" in login_page

    response = client.post("/login", data={"login_username": "demo", "login_password": "PantryDemo!2026"})

    assert response.status_code == 302
    assert response.headers["Location"] == "/dashboard"
