# AI Fridge System (Ingredient & Recipe Manager)

[日本語](README.md) | **English** | [中文](README.zh-CN.md)

A web app where AI recognizes ingredients from a photo, adds them to your pantry and suggests recipes you can make. **HAL EVENT WEEK Bronze Prize (Mar 2026)**

Demo: <https://fridge.masteren.cloud/>

<img src="docs/images/demo.jpg" alt="Recognizing ingredients from a photo and suggesting recipes" width="720">

## Tech

| | |
| --- | --- |
| Backend | Python / Flask 3 / SQLite |
| AI | OpenAI Responses API (`gpt-6-luna`, image input + Structured Outputs) |
| Frontend | Jinja2, CSS, JavaScript (separate desktop / mobile pages) |
| Infrastructure | Ubuntu / nginx / gunicorn (Tencent Cloud) |

## Highlights

- AI output fixed with a JSON schema so its format never drifts
- Results for demo images cached by SHA-256 and returned instantly without an API call
- Recipes ranked SSS–C by ingredient match and nutrition score

## Getting started

```bash
cd public/fridge
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY=sk-... FLASK_SECRET_KEY=any-random-string
python -c "import db; db.init_db(); db.seed_data()"   # first time only
python app.py                                          # http://localhost:5000
```

The debugger is off by default. To use it during development, start with `FLASK_DEBUG=1 python app.py`.

## Tests

```bash
# run from the repository root
pip install pytest
python -m pytest tests -q
```

The tests use a temporary database file and never call the OpenAI API. GitHub Actions (`.github/workflows/test.yml`) runs them on every push and pull request.

## License

[MIT](LICENSE) (source code only; images and demo data such as `public/fridge/static/` are not covered)
