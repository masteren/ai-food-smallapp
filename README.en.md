# AI Fridge System (Ingredient & Recipe Manager)

[日本語](README.md) | **English** | [中文](README.zh-CN.md)

Just take a photo of your fridge or shopping bag: AI recognizes the ingredients, adds them to your pantry,
and suggests recipes you can make with what you have, balanced for nutrition.

**HAL EVENT WEEK Bronze Prize (Mar 2026)**

Demo: <https://fridge.masteren.cloud/>

<img src="docs/images/demo.jpg" alt="Recognizing ingredients from a photo, adding them to the pantry and suggesting recipes" width="720">

## Theme

The goal is to solve everyday problems like "I don't know what's in my fridge" and "I end up throwing food away"
with a single photo. Using image recognition instead of manual entry keeps the habit easy to maintain.

## Main features

- **Ingredient recognition from photos** … upload a photo and OpenAI's vision model returns ingredient names,
  quantities and units as JSON. You can correct the result on screen before saving it to the pantry.
- **Pantry management** … add, edit and delete ingredients. Items expiring within 7 days appear in notifications.
- **Recipe suggestions** … registered recipes (50 initially, 70 in the demo) are ranked (SSS–C) by how well they
  match your ingredients and by a nutrition score. You can filter by goals such as "low fat".
- **Recipe editing** … edit ingredients, steps and nutrition values (kcal / protein / fat / carbs) on screen.
- **Cooking log and nutrition** … record what you cooked and see this week's history and protein totals.
- **Mobile support** … phone access is detected automatically and switched to dedicated pages (`/m/...`).
  A JSON API is also provided for the Android app.

## Tech stack

| Area | Technology |
| --- | --- |
| Backend | Python / Flask 3 |
| Database | SQLite |
| AI | OpenAI Responses API (`gpt-4.1-mini`, image input + Structured Outputs) |
| Frontend | Jinja2 templates, CSS, JavaScript |
| Infrastructure | Ubuntu / nginx / gunicorn / Let's Encrypt (Tencent Cloud) |

## Files

The app lives in `public/fridge/`.

| File | Role |
| --- | --- |
| `app.py` | Routing, recipe ranking, demo cache, etc. |
| `db.py` | Table definitions and SQL; all database access is here |
| `services/openai_vision.py` | Calls the OpenAI API to recognize ingredients |
| `recipes_data.py` | Initial recipe data (50 recipes) |
| `templates/` | Desktop pages (Jinja2) |
| `templates/mobile/` | Mobile pages |
| `static/` | CSS, images, mobile JS, demo sample images |

## Getting started

```bash
cd public/fridge

python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt gunicorn

# Environment variables (required)
export OPENAI_API_KEY=sk-...
export FLASK_SECRET_KEY=any-random-string

# First time only: load the initial recipe data
python -c "import db; db.init_db(); db.seed_data()"

# Run
python app.py
```

Open <http://localhost:5000> in your browser and register a user.

- `db.sqlite3` is created automatically (not tracked by Git).
- If `FLASK_SECRET_KEY` is not set, the app refuses to start (there is deliberately no default value).
- In production it runs on gunicorn + nginx.

## Pages

| URL | Content |
| --- | --- |
| `/` | Start page |
| `/auth` | Log in / register |
| `/home` | Home: pantry count, items expiring soon, recommended recipes |
| `/recognize` | Recognize ingredients from a photo and add them to the pantry |
| `/pantry` | Pantry list and editing |
| `/recipes` | Recipe list (ranked, filterable by goal) |
| `/recipes/<id>` | Recipe details, editing, "cooked it" log |
| `/nutrition` | Nutrition totals |
| `/notifications` | Expiry notifications |
| `/m/...` | Mobile versions of the above |

## Design highlights

### Fixing the AI output with a JSON schema

Used as is, the vision model's reply changes shape slightly every time.
With OpenAI Structured Outputs (`json_schema`, `strict: true`) the shape is fixed to
`name` (Japanese name), `name_en`, `quantity`, `unit` and `confidence`.
Timeouts and non-JSON replies raise dedicated exception classes so the page can show an error.

### Caching results for demo images

At exhibitions the same sample images are used again and again. Recognition results are saved to files,
keyed by the image's SHA-256 hash, and returned instantly from the second time on without calling the API.
This makes responses faster and keeps API costs down.

### Ranking recipes

The match rate with your ingredients (up to 60 points) and a nutrition score (up to 40 points from protein,
vegetables, calories and fat) are added up and shown in six grades from SSS to C.
Missing required ingredients cost points, so "recipes you can make right now" rise to the top.

### Switching between desktop and mobile pages

Client Hints (`Sec-CH-UA-Mobile`) are checked first, with the User-Agent as a fallback for browsers that don't
send them. Phones get a dedicated layout that is easy to use with one hand.

### Security

- Passwords are stored hashed with `pbkdf2:sha256`. Registration requires at least 10 characters with
  upper case, lower case, digits and symbols.
- The API key and session secret are read from environment variables and never stored in the code or repository.
- All SQL values are passed as placeholders (`?`).

## License

The [MIT License](LICENSE) covers the source code only. Images and demo data such as `public/fridge/static/` are not covered.
