import hashlib
import json
import os
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace

import pytest
from werkzeug.security import generate_password_hash

APP_DIR = Path(__file__).resolve().parents[1] / "public" / "fridge"
sys.path.insert(0, str(APP_DIR))

os.environ["FLASK_SECRET_KEY"] = "test-secret-key"
os.environ.pop("OPENAI_API_KEY", None)
os.environ.pop("DEMO_ONLY", None)

import db  # noqa: E402

# app.py creates its tables while it is being imported, so db has to point at a
# throwaway file before that happens. Each test then gets its own file (see below).
_import_dir = tempfile.TemporaryDirectory(prefix="fridge-tests-", ignore_cleanup_errors=True)
db.DB_PATH = Path(_import_dir.name) / "import.sqlite3"

import app as fridge  # noqa: E402
import services.openai_vision as openai_vision  # noqa: E402

PASSWORD = "Fridge-Test-2026"


class _ForbiddenOpenAI:
    def __init__(self, *args, **kwargs):
        raise AssertionError("tests must not create a real OpenAI client")


class FakeOpenAI:
    """Stands in for openai.OpenAI: records every call and returns a canned response."""

    def __init__(self):
        self.calls = []
        self.error = None
        self.output_text = json.dumps(
            {
                "ingredients": [
                    {"name": "卵", "name_en": "egg", "quantity": 6, "confidence": 0.93, "unit": "個"},
                    {"name": "牛乳", "name_en": "milk", "quantity": 1, "confidence": 0.8, "unit": "本"},
                    {"name": "", "name_en": None, "quantity": None, "confidence": None, "unit": None},
                ]
            },
            ensure_ascii=False,
        )
        self.responses = self

    def create(self, **kwargs):
        self.calls.append(kwargs)
        if self.error is not None:
            raise self.error
        return SimpleNamespace(output_text=self.output_text)


@pytest.fixture(autouse=True)
def isolated_app(tmp_path, monkeypatch):
    """Fresh SQLite file and cache directory per test, and no way to reach OpenAI."""
    monkeypatch.setattr(db, "DB_PATH", tmp_path / "test.sqlite3")
    db.init_db()

    cache_dir = tmp_path / "demo_cache"
    monkeypatch.setattr(
        fridge,
        "_demo_cache_path",
        lambda image_bytes: cache_dir / f"{hashlib.sha256(image_bytes).hexdigest()}.json",
    )
    monkeypatch.setattr(fridge, "DEMO_ONLY", False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.setattr(openai_vision, "OpenAI", _ForbiddenOpenAI)
    # The default 1,000,000 PBKDF2 rounds cost about half a second per registration.
    monkeypatch.setattr(
        fridge,
        "generate_password_hash",
        lambda password, method=None: generate_password_hash(password, method="pbkdf2:sha256:1000"),
    )
    fridge.app.config["TESTING"] = True


@pytest.fixture()
def client():
    return fridge.app.test_client()


@pytest.fixture()
def demo_client(seeded):
    """Logged in as the seeded demo user, who has a pantry and cooking / recognition history."""
    demo = fridge.app.test_client()
    with demo.session_transaction() as session:
        session["user_id"] = db.get_user_by_username("demo")["id"]
    return demo


@pytest.fixture()
def new_user():
    """Returns a function that registers a user and hands back a logged-in client."""

    def _new_user(username):
        user_client = fridge.app.test_client()
        response = user_client.post("/register", data={"username": username, "password": PASSWORD})
        assert response.status_code == 302
        user_client.user_id = db.get_user_by_username(username)["id"]
        return user_client

    return _new_user


@pytest.fixture()
def seeded():
    """The demo user, its pantry and the 50 recipes from recipes_data.py."""
    db.seed_data()


@pytest.fixture()
def fake_openai(monkeypatch):
    fake = FakeOpenAI()
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test-not-a-real-key")
    monkeypatch.setattr(openai_vision, "OpenAI", lambda **kwargs: fake)
    return fake
