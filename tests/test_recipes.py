import json
from datetime import date

from flask import session

import app as fridge
import db
from recipes_data import INTERNATIONAL_RECIPES


def recipe_id(title):
    return next(r["id"] for r in db.fetch_recipes() if r["title"] == title)


def stock(user_id, *names):
    for name in names:
        db.upsert_pantry_item(user_id, name, 1, "個")


def ranked_by_title(user_id, **filters):
    return {r["title"]: r for r in fridge._build_ranked_recipes(user_id, **filters)}


def test_seed_loads_every_recipe_once(seeded):
    db.seed_data(force=True)

    titles = [r["title"] for r in db.fetch_recipes()]
    assert len(titles) == len(INTERNATIONAL_RECIPES) == 50
    assert len(set(titles)) == 50


def test_list_match_rate_counts_the_first_two_ingredients(seeded, new_user):
    alice = new_user("alice")
    # 親子丼 = 鶏肉, 鶏卵, 玉ねぎ / トマト卵炒め = トマト, 鶏卵 / カレーライス = カレールー, じゃがいも, ...
    stock(alice.user_id, "鶏肉", "鶏卵")

    recipes = ranked_by_title(alice.user_id, selected_view="all")

    oyakodon = recipes["親子丼"]
    assert (oyakodon["match_rate"], oyakodon["match_count"], oyakodon["missing_required"]) == (100, 2, 0)
    assert [item["name"] for item in oyakodon["match_items"]] == ["鶏肉", "鶏卵"]

    tomato_egg = recipes["トマト卵炒め"]
    assert (tomato_egg["match_rate"], tomato_egg["match_count"], tomato_egg["missing_required"]) == (50, 1, 1)

    curry = recipes["カレーライス"]
    assert (curry["match_rate"], curry["match_count"], curry["missing_required"]) == (0, 0, 2)


def test_third_ingredient_does_not_change_the_list_match_rate(seeded, new_user):
    alice = new_user("alice")
    stock(alice.user_id, "玉ねぎ")

    assert ranked_by_title(alice.user_id, selected_view="all")["親子丼"]["match_rate"] == 0


def test_score_is_match_points_plus_nutrition_points(seeded, new_user):
    alice = new_user("alice")
    stock(alice.user_id, "鶏肉", "鶏卵")

    recipes = ranked_by_title(alice.user_id, selected_view="all")

    # 親子丼: match 60 + (kcal 420 <= 500: 10) + (fat 14 <= 15: 10) = 80
    assert (recipes["親子丼"]["total_score"], recipes["親子丼"]["grade"]) == (80, "SS")
    # トマト卵炒め: match 60 * 0.5 - 8 = 22, nutrition veg 2 + kcal 240 + fat 14 = 30
    assert (recipes["トマト卵炒め"]["total_score"], recipes["トマト卵炒め"]["grade"]) == (52, "B")


def test_default_list_is_the_top_15_by_score(seeded, new_user):
    alice = new_user("alice")
    stock(alice.user_id, "鶏肉", "鶏卵")

    top = fridge._build_ranked_recipes(alice.user_id)
    everything = fridge._build_ranked_recipes(alice.user_id, selected_view="all")

    assert len(top) == 15
    assert len(everything) == 50
    scores = [r["total_score"] for r in everything]
    assert scores == sorted(scores, reverse=True)
    assert top == everything[:15]
    assert top[0]["title"] == "親子丼"


def test_quick_and_low_fat_filters(seeded, new_user):
    alice = new_user("alice")

    quick = fridge._build_ranked_recipes(alice.user_id, selected_filter="quick", selected_view="all")
    low_fat = fridge._build_ranked_recipes(alice.user_id, selected_goal="low_fat", selected_view="all")

    assert quick and all(int(r["time"].rstrip("分")) <= 15 for r in quick)
    assert low_fat and all(json.loads(r["nutrition_json"])["fat"] <= 15 for r in low_fat)
    assert len(quick) < 50 and len(low_fat) < 50


def test_detail_match_rate_counts_every_ingredient(seeded, new_user):
    alice = new_user("alice")
    stock(alice.user_id, "鶏肉", "鶏卵")

    with fridge.app.test_request_context():
        session["user_id"] = alice.user_id
        context = fridge._build_recipe_detail_context(recipe_id("親子丼"))

    assert (context["matched_count"], context["total_ingredients"], context["match_rate"]) == (2, 3, 66)


def test_detail_page_shows_the_match_rate(seeded, new_user):
    alice = new_user("alice")
    stock(alice.user_id, "鶏肉", "鶏卵")

    page = alice.get(f"/recipes/{recipe_id('親子丼')}").get_data(as_text=True)

    assert "材料 3 件のうち 2 件が在庫にあります（一致率 66%）" in page


def test_match_uses_my_pantry_only(seeded, new_user):
    alice = new_user("alice")
    bob = new_user("bob")
    stock(alice.user_id, "鶏肉", "鶏卵")

    assert ranked_by_title(bob.user_id, selected_view="all")["親子丼"]["match_rate"] == 0


def test_unknown_recipe_goes_back_to_the_list(seeded, new_user):
    alice = new_user("alice")

    assert alice.get("/recipes/9999").headers["Location"] == "/recipes"
    assert alice.get("/m/recipes/9999").headers["Location"] == "/m/recipes"


def test_cooking_a_recipe_is_recorded_for_me_only(seeded, new_user):
    alice = new_user("alice")
    bob = new_user("bob")
    oyakodon = recipe_id("親子丼")

    alice.post(f"/recipes/{oyakodon}/cook")

    history = db.fetch_recently_used_recipes(alice.user_id)
    assert [(r["title"], r["last_cooked_date"]) for r in history] == [("親子丼", date.today().isoformat())]
    assert "親子丼" in alice.get("/recently-used").get_data(as_text=True)
    assert db.fetch_recently_used_recipes(bob.user_id) == []


def test_nutrition_uses_sample_numbers_until_something_is_cooked(seeded, new_user):
    alice = new_user("alice")

    before = fridge._build_nutrition_context(alice.user_id)
    alice.post(f"/recipes/{recipe_id('親子丼')}/cook")
    after = fridge._build_nutrition_context(alice.user_id)

    assert before["is_sample"] is True
    assert after["is_sample"] is False
    # 親子丼 420 kcal + one bowl of rice 252 kcal
    assert after["today_totals"] == {"kcal": 672, "protein": 28, "veg_score": 1}
    assert "サンプルの数値です" not in alice.get("/nutrition").get_data(as_text=True)
    assert "サンプルの数値です" in alice.get("/nutrition?demo=1").get_data(as_text=True)


def test_edit_saves_ingredients_and_steps(seeded, new_user):
    alice = new_user("alice")
    oyakodon = recipe_id("親子丼")

    response = alice.post(
        f"/recipes/{oyakodon}/edit",
        data={"ingredients_text": "鶏肉 | 250 | g | 一口大\n鶏卵 | 3 | 個", "steps_text": "煮る\n卵でとじる"},
    )

    assert response.status_code == 302
    saved = db.fetch_recipe_by_id(oyakodon)
    assert json.loads(saved["ingredients_json"]) == [
        {"name": "鶏肉", "quantity": "250", "unit": "g", "note": "一口大"},
        {"name": "鶏卵", "quantity": "3", "unit": "個"},
    ]
    assert json.loads(saved["steps_json"]) == ["煮る", "卵でとじる"]
    assert saved["title"] == "親子丼"


def test_edit_with_a_malformed_line_changes_nothing(seeded, new_user):
    alice = new_user("alice")
    oyakodon = recipe_id("親子丼")
    before = db.fetch_recipe_by_id(oyakodon)

    response = alice.post(
        f"/recipes/{oyakodon}/edit",
        data={"ingredients_text": "鶏肉 | 250", "steps_text": "煮る"},
    )

    assert response.status_code == 200
    assert "材料 1行目は「食材名 | 量 | 単位」の形式で入力してください。" in response.get_data(as_text=True)
    assert db.fetch_recipe_by_id(oyakodon) == before


def test_search_matches_title_and_description(seeded, demo_client):
    page = demo_client.get("/search?q=カレー").get_data(as_text=True)

    assert "カレーライス" in page
    assert "グリーンカレー" in page
    assert "インドバターチキン" in page  # description: カレールー
    assert "親子丼" not in page


def test_names_from_recognition_match_recipe_names(seeded, new_user):
    """画像認識は「卵」「ミニトマト」「鶏肉（手羽元）」、レシピは「鶏卵」「トマト」「鶏肉」と書く。"""
    alice = new_user("alice")
    stock(alice.user_id, "卵", "ミニトマト", "鶏肉（手羽元）")
    recipes = ranked_by_title(alice.user_id, selected_view="all")
    assert recipes["トマト卵炒め"]["match_rate"] == 100
    assert recipes["親子丼"]["match_rate"] == 100


def test_specific_meat_covers_generic_meat_but_not_the_other_way():
    from services.ingredient_names import available, canonical
    assert {"鶏肉", "肉"} <= available(["鶏もも肉"])
    assert "鶏もも肉" not in available(["鶏肉"])
    assert canonical("牛乳") == "牛乳"


def test_raw_rice_covers_cooked_rice_but_not_the_other_way(seeded, new_user):
    """最初から入っている在庫は「米」、チャーハンなどのレシピは「米飯」と書く。"""
    from services.ingredient_names import available
    assert "米飯" in available(["米"])
    assert "米" not in available(["ご飯"])
    alice = new_user("alice")
    stock(alice.user_id, "米", "鶏卵", "鶏肉")
    assert ranked_by_title(alice.user_id, selected_view="all")["親子丼"]["match_rate"] == 100
