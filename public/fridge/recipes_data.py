# 材料の並び順に意味がある: db.seed_data() は先頭 2 つを必須食材（role=required）として登録し、
# レシピ一覧の一致率はその 2 つが在庫にあるかで計算する。
INTERNATIONAL_RECIPES = [
    # 日本
    {
        "title": "カレーライス",
        "region": "日本",
        "description": "肉と野菜をルーで煮込む",
        "ingredients": [
            {"name": "カレールー", "quantity": 2, "unit": "個"},
            {"name": "じゃがいも", "quantity": 1, "unit": "個"},
            {"name": "人参", "quantity": 1, "unit": "個"},
            {"name": "肉", "quantity": 200, "unit": "g"},
        ],
        "steps": [
            "肉と野菜を炒める",
            "水を加えて沸騰させる",
            "カレールーを加えて20分煮込む",
        ],
        "nutrition": {"kcal": 580, "protein": 24, "fat": 20, "carb": 72, "salt": 1.8, "veg_score": 2},
    },
    {
        "title": "親子丼",
        "region": "日本",
        "description": "鶏肉と玉ねぎを煮て卵でとじる丼",
        "ingredients": [
            {"name": "鶏肉", "quantity": 200, "unit": "g"},
            {"name": "鶏卵", "quantity": 2, "unit": "個"},
            {"name": "玉ねぎ", "quantity": 0.5, "unit": "個"},
        ],
        "steps": [
            "鶏肉を切り、玉ねぎを細切りにする",
            "鶏肉を醤油ベースのタレで煮込む",
            "溶き卵を流し入れ、半熟のうちにご飯にのせる",
        ],
        "nutrition": {"kcal": 420, "protein": 28, "fat": 14, "carb": 48, "salt": 1.4, "veg_score": 1},
    },
    {
        "title": "生姜焼き",
        "region": "日本",
        "description": "豚肉を生姜だれで炒める",
        "ingredients": [
            {"name": "豚肉", "quantity": 300, "unit": "g"},
            {"name": "生姜", "quantity": 3, "unit": "枚"},
        ],
        "steps": [
            "生姜を千切りにする",
            "豚肉を色が変わるまで炒める",
            "生姜と調味液を加えて炒める",
        ],
        "nutrition": {"kcal": 360, "protein": 32, "fat": 18, "carb": 12, "salt": 1.3, "veg_score": 0},
    },
    {
        "title": "唐揚げ",
        "region": "日本",
        "description": "醤油で下味をつけた鶏もも肉の揚げ物",
        "ingredients": [
            {"name": "鶏もも肉", "quantity": 400, "unit": "g"},
            {"name": "醤油", "quantity": 3, "unit": "大さじ"},
        ],
        "steps": [
            "鶏肉を醤油に漬ける",
            "小麦粉をつけて揚げる",
            "油を切る",
        ],
        "nutrition": {"kcal": 520, "protein": 38, "fat": 28, "carb": 16, "salt": 1.6, "veg_score": 0},
    },
    {
        "title": "焼きうどん",
        "region": "日本",
        "description": "うどんを肉・野菜と醤油で炒める",
        "ingredients": [
            {"name": "うどん", "quantity": 300, "unit": "g"},
            {"name": "野菜", "quantity": 150, "unit": "g"},
            {"name": "肉", "quantity": 150, "unit": "g"},
        ],
        "steps": [
            "肉と野菜を炒める",
            "うどんを加えて炒める",
            "醤油と調味液を加えて混ぜ合わせる",
        ],
        "nutrition": {"kcal": 480, "protein": 24, "fat": 14, "carb": 64, "salt": 2.0, "veg_score": 1},
    },
    {
        "title": "味噌汁",
        "region": "日本",
        "description": "昆布だしと豆腐の味噌汁",
        "ingredients": [
            {"name": "味噌", "quantity": 2, "unit": "大さじ"},
            {"name": "豆腐", "quantity": 150, "unit": "g"},
            {"name": "昆布", "quantity": 5, "unit": "g"},
        ],
        "steps": [
            "昆布で出汁を作る",
            "豆腐を加える",
            "味噌で味付けする",
        ],
        "nutrition": {"kcal": 120, "protein": 10, "fat": 4, "carb": 10, "salt": 1.8, "veg_score": 1},
    },
    {
        "title": "てり焼きチキン",
        "region": "日本",
        "description": "甘辛い味わい、ご飯に合う",
        "ingredients": [
            {"name": "鶏肉", "quantity": 300, "unit": "g"},
            {"name": "てり焼きソース", "quantity": 4, "unit": "大さじ"},
        ],
        "steps": [
            "鶏肉を両面焼く",
            "てり焼きソースを加える",
            "タレにとろみがつくまで煮込む",
        ],
        "nutrition": {"kcal": 340, "protein": 32, "fat": 14, "carb": 16, "salt": 1.5, "veg_score": 0},
    },
    {
        "title": "オムライス",
        "region": "日本",
        "description": "トマトソースで炒めたご飯を卵で包む",
        "ingredients": [
            {"name": "米飯", "quantity": 2, "unit": "杯"},
            {"name": "鶏卵", "quantity": 3, "unit": "個"},
            {"name": "トマトソース", "quantity": 2, "unit": "大さじ"},
        ],
        "steps": [
            "トマトソースでご飯を炒める",
            "薄焼き卵でご飯を包む",
            "トマトソースをかける",
        ],
        "nutrition": {"kcal": 450, "protein": 16, "fat": 18, "carb": 56, "salt": 1.2, "veg_score": 1},
    },
    # 中国
    {
        "title": "卵チャーハン",
        "region": "中国",
        "description": "卵とネギだけで作る炒飯",
        "ingredients": [
            {"name": "米飯", "quantity": 2, "unit": "杯"},
            {"name": "鶏卵", "quantity": 2, "unit": "個"},
            {"name": "ネギ", "quantity": 2, "unit": "本"},
        ],
        "steps": [
            "卵を溶き、半熟まで炒めて取り出す",
            "フライパンの油でご飯を炒め、ネギを加える",
            "卵を戻して手早く混ぜ合わせる",
        ],
        "nutrition": {"kcal": 480, "protein": 14, "fat": 12, "carb": 72, "salt": 1.2, "veg_score": 1},
    },
    {
        "title": "麻婆豆腐",
        "region": "中国",
        "description": "豆腐と豚ひき肉を辛味噌で煮る四川料理",
        "ingredients": [
            {"name": "豆腐", "quantity": 400, "unit": "g"},
            {"name": "豚ひき肉", "quantity": 150, "unit": "g"},
            {"name": "辛味噌", "quantity": 2, "unit": "大さじ"},
        ],
        "steps": [
            "豆腐を切って湯通しし、水気を切る",
            "ひき肉を炒め、辛味噌を加えて香りを出す",
            "豆腐を加えて軽く混ぜ、スープを加えて10分煮込む",
        ],
        "nutrition": {"kcal": 320, "protein": 28, "fat": 18, "carb": 12, "salt": 2.0, "veg_score": 1},
    },
    {
        "title": "トマト卵炒め",
        "region": "中国",
        "description": "トマトと卵を炒める中国の家庭料理",
        "ingredients": [
            {"name": "トマト", "quantity": 2, "unit": "個"},
            {"name": "鶏卵", "quantity": 3, "unit": "個"},
        ],
        "steps": [
            "トマトを切り、卵を溶く",
            "卵を半熟まで炒めて取り出す",
            "トマトを汁が出るまで炒め、卵を戻して手早く炒める",
        ],
        "nutrition": {"kcal": 240, "protein": 12, "fat": 14, "carb": 18, "salt": 0.8, "veg_score": 2},
    },
    {
        "title": "宮保鶏丁",
        "region": "中国",
        "description": "鶏肉とピーナッツの甘辛炒め",
        "ingredients": [
            {"name": "鶏肉", "quantity": 300, "unit": "g"},
            {"name": "ピーナッツ", "quantity": 100, "unit": "g"},
            {"name": "唐辛子", "quantity": 2, "unit": "個"},
        ],
        "steps": [
            "鶏肉をさいの目に切って炒める",
            "唐辛子とピーナッツを加えて炒める",
            "調味液を加えて手早く混ぜ合わせる",
        ],
        "nutrition": {"kcal": 420, "protein": 32, "fat": 22, "carb": 16, "salt": 1.5, "veg_score": 1},
    },
    {
        "title": "青唐辛子炒め",
        "region": "中国",
        "description": "豚肉と青唐辛子の細切り炒め",
        "ingredients": [
            {"name": "豚肉", "quantity": 250, "unit": "g"},
            {"name": "青唐辛子", "quantity": 2, "unit": "個"},
        ],
        "steps": [
            "豚肉と青唐辛子を千切りにする",
            "肉を手早く炒めて火を通す",
            "青唐辛子を加えて1分炒める",
        ],
        "nutrition": {"kcal": 280, "protein": 28, "fat": 14, "carb": 8, "salt": 1.2, "veg_score": 1},
    },
    {
        "title": "ジャージャー麺",
        "region": "中国",
        "description": "肉味噌をかける中国北部の麺料理",
        "ingredients": [
            {"name": "麺", "quantity": 300, "unit": "g"},
            {"name": "ひき肉", "quantity": 150, "unit": "g"},
            {"name": "豆板醤", "quantity": 3, "unit": "大さじ"},
        ],
        "steps": [
            "ひき肉を炒めて豆板醤を加える",
            "麺を茹でて水を切る",
            "肉味噌を麺にかける",
        ],
        "nutrition": {"kcal": 520, "protein": 22, "fat": 16, "carb": 72, "salt": 1.8, "veg_score": 0},
    },
    {
        "title": "酸辣湯",
        "region": "中国",
        "description": "酢と唐辛子で味をつける豆腐と卵のスープ",
        "ingredients": [
            {"name": "豆腐", "quantity": 200, "unit": "g"},
            {"name": "鶏卵", "quantity": 1, "unit": "個"},
            {"name": "酢", "quantity": 2, "unit": "大さじ"},
            {"name": "唐辛子", "quantity": 1, "unit": "個"},
        ],
        "steps": [
            "出汁を沸騰させて豆腐を加える",
            "溶き卵を流し入れる",
            "酢と唐辛子で味付けする",
        ],
        "nutrition": {"kcal": 180, "protein": 14, "fat": 8, "carb": 12, "salt": 1.5, "veg_score": 1},
    },
    {
        "title": "焼き餃子",
        "region": "中国",
        "description": "皮を焼いてから水を加えて蒸す餃子",
        "ingredients": [
            {"name": "餃子の皮", "quantity": 20, "unit": "枚"},
            {"name": "餃子のあん", "quantity": 200, "unit": "g"},
        ],
        "steps": [
            "あんを皮で包む",
            "フライパンに油をひき、底面がきつね色になるまで焼く",
            "水を加えて蓋をし、水分がなくなるまで蒸す",
        ],
        "nutrition": {"kcal": 380, "protein": 18, "fat": 12, "carb": 48, "salt": 1.6, "veg_score": 1},
    },
    # 韓国
    {
        "title": "ビビンバ",
        "region": "韓国",
        "description": "野菜をのせてコチュジャンで混ぜるご飯",
        "ingredients": [
            {"name": "米飯", "quantity": 2, "unit": "杯"},
            {"name": "野菜", "quantity": 200, "unit": "g"},
            {"name": "コチュジャン", "quantity": 2, "unit": "大さじ"},
        ],
        "steps": [
            "野菜を細切りにして、炒めるか湯通しする",
            "ご飯を丼に盛り、野菜をのせる",
            "コチュジャンをかけてよく混ぜる",
        ],
        "nutrition": {"kcal": 320, "protein": 12, "fat": 6, "carb": 56, "salt": 1.5, "veg_score": 3},
    },
    {
        "title": "部隊鍋",
        "region": "韓国",
        "description": "留学生の味方",
        "ingredients": [
            {"name": "インスタントラーメン", "quantity": 100, "unit": "g"},
            {"name": "ソーセージ", "quantity": 150, "unit": "g"},
            {"name": "キムチ", "quantity": 100, "unit": "g"},
        ],
        "steps": [
            "出汁を沸騰させてソーセージとキムチを加える",
            "ラーメンを加える",
            "麺が柔らかくなるまで煮込む",
        ],
        "nutrition": {"kcal": 380, "protein": 18, "fat": 14, "carb": 48, "salt": 2.2, "veg_score": 0},
    },
    {
        "title": "キムチ炒飯",
        "region": "韓国",
        "description": "キムチを炒めてご飯と卵を合わせる",
        "ingredients": [
            {"name": "米飯", "quantity": 2, "unit": "杯"},
            {"name": "キムチ", "quantity": 150, "unit": "g"},
            {"name": "鶏卵", "quantity": 1, "unit": "個"},
        ],
        "steps": [
            "キムチを細かく切って汁が出るまで炒める",
            "ご飯を加えて手早く混ぜ合わせる",
            "卵を流し入れてかき混ぜる",
        ],
        "nutrition": {"kcal": 340, "protein": 10, "fat": 8, "carb": 56, "salt": 1.8, "veg_score": 1},
    },
    {
        "title": "トッポギ",
        "region": "韓国",
        "description": "餅をコチュジャンで炒める韓国の屋台料理",
        "ingredients": [
            {"name": "トッポギ用の餅", "quantity": 300, "unit": "g"},
            {"name": "コチュジャン", "quantity": 3, "unit": "大さじ"},
        ],
        "steps": [
            "餅をお湯で柔らかくする",
            "少し焦げ目がつくまで炒める",
            "コチュジャンを加えて手早く混ぜ合わせる",
        ],
        "nutrition": {"kcal": 280, "protein": 4, "fat": 6, "carb": 56, "salt": 1.6, "veg_score": 0},
    },
    {
        "title": "チヂミ",
        "region": "韓国",
        "description": "外がカリッと中がふんわり",
        "ingredients": [
            {"name": "小麦粉", "quantity": 200, "unit": "g"},
            {"name": "野菜", "quantity": 150, "unit": "g"},
        ],
        "steps": [
            "小麦粉と塩と水で生地を作る",
            "野菜を混ぜる",
            "両面がカリカリになるまで焼く",
        ],
        "nutrition": {"kcal": 260, "protein": 8, "fat": 8, "carb": 40, "salt": 1.2, "veg_score": 2},
    },
    # イタリア
    {
        "title": "カルボナーラ",
        "region": "イタリア",
        "description": "卵とベーコンのパスタ",
        "ingredients": [
            {"name": "パスタ", "quantity": 300, "unit": "g"},
            {"name": "鶏卵", "quantity": 3, "unit": "個"},
            {"name": "ベーコン", "quantity": 100, "unit": "g"},
        ],
        "steps": [
            "ベーコンを細かく切って焼く",
            "パスタをアルデンテに茹でる",
            "卵黄をベーコンの脂と混ぜ、熱いパスタに加える",
        ],
        "nutrition": {"kcal": 520, "protein": 24, "fat": 22, "carb": 58, "salt": 1.4, "veg_score": 0},
    },
    {
        "title": "トマトミートソースパスタ",
        "region": "イタリア",
        "description": "ひき肉とトマトを30分煮込んだソースのパスタ",
        "ingredients": [
            {"name": "パスタ", "quantity": 300, "unit": "g"},
            {"name": "ひき肉", "quantity": 200, "unit": "g"},
            {"name": "トマト", "quantity": 300, "unit": "g"},
        ],
        "steps": [
            "ひき肉を色が変わるまで炒める",
            "トマトを加えて30分煮込む",
            "パスタを盛ってソースをかける",
        ],
        "nutrition": {"kcal": 480, "protein": 22, "fat": 14, "carb": 62, "salt": 1.3, "veg_score": 1},
    },
    {
        "title": "ニンニクオリーブオイルパスタ",
        "region": "イタリア",
        "description": "ニンニクとオリーブオイルだけのパスタ",
        "ingredients": [
            {"name": "パスタ", "quantity": 300, "unit": "g"},
            {"name": "ニンニク", "quantity": 4, "unit": "片"},
            {"name": "オリーブオイル", "quantity": 4, "unit": "大さじ"},
        ],
        "steps": [
            "オリーブオイルでニンニクを炒める",
            "パスタをアルデンテに茹でて水を切る",
            "オリーブオイルとパスタを混ぜ合わせる",
        ],
        "nutrition": {"kcal": 420, "protein": 14, "fat": 16, "carb": 56, "salt": 0.8, "veg_score": 0},
    },
    {
        "title": "フライパンピザ",
        "region": "イタリア",
        "description": "オーブンを使わずフライパンで焼くピザ",
        "ingredients": [
            {"name": "ピザ生地", "quantity": 1, "unit": "枚"},
            {"name": "トマトソース", "quantity": 3, "unit": "大さじ"},
            {"name": "チーズ", "quantity": 100, "unit": "g"},
        ],
        "steps": [
            "ピザ生地をフライパンに入れる",
            "トマトソースを塗ってチーズをのせる",
            "弱火で底面がきつね色になるまで焼く",
        ],
        "nutrition": {"kcal": 380, "protein": 16, "fat": 14, "carb": 48, "salt": 1.6, "veg_score": 0},
    },
    {
        "title": "イタリアンラタトゥイユ",
        "region": "イタリア",
        "description": "ナスとトマトの煮込み",
        "ingredients": [
            {"name": "ナス", "quantity": 200, "unit": "g"},
            {"name": "トマト", "quantity": 200, "unit": "g"},
        ],
        "steps": [
            "野菜を切る",
            "オリーブオイルで少ししんなりするまで焼く",
            "トマトを加えて20分煮込む",
        ],
        "nutrition": {"kcal": 180, "protein": 6, "fat": 8, "carb": 24, "salt": 1.0, "veg_score": 3},
    },
    # フランス
    {
        "title": "ハムチーズクレープ",
        "region": "フランス",
        "description": "フランスの屋台料理",
        "ingredients": [
            {"name": "クレープ生地", "quantity": 200, "unit": "g"},
            {"name": "ハム", "quantity": 100, "unit": "g"},
            {"name": "チーズ", "quantity": 80, "unit": "g"},
        ],
        "steps": [
            "クレープ生地を薄く焼く",
            "ハムとチーズをのせる",
            "折りたたむか巻く",
        ],
        "nutrition": {"kcal": 340, "protein": 18, "fat": 14, "carb": 36, "salt": 1.5, "veg_score": 0},
    },
    {
        "title": "フレンチオムレツ",
        "region": "フランス",
        "description": "なめらかな食感",
        "ingredients": [
            {"name": "鶏卵", "quantity": 3, "unit": "個"},
            {"name": "バター", "quantity": 2, "unit": "大さじ"},
        ],
        "steps": [
            "卵を溶く",
            "バターを溶かして卵液を注ぐ",
            "弱火で絶えずかき混ぜ、半熟で止める",
        ],
        "nutrition": {"kcal": 240, "protein": 16, "fat": 18, "carb": 2, "salt": 0.6, "veg_score": 0},
    },
    {
        "title": "玉ねぎスープ",
        "region": "フランス",
        "description": "玉ねぎを焦げ色がつくまで炒めて煮るスープ",
        "ingredients": [
            {"name": "玉ねぎ", "quantity": 500, "unit": "g"},
            {"name": "パン", "quantity": 2, "unit": "枚"},
        ],
        "steps": [
            "玉ねぎを細切りにして焦げ色がつくまで炒める",
            "出汁を加えて30分煮込む",
            "器に盛ってパンとチーズをのせる",
        ],
        "nutrition": {"kcal": 200, "protein": 8, "fat": 6, "carb": 28, "salt": 1.4, "veg_score": 1},
    },
    {
        "title": "クリームキノコチキン",
        "region": "フランス",
        "description": "鶏肉とキノコの生クリーム煮",
        "ingredients": [
            {"name": "鶏肉", "quantity": 400, "unit": "g"},
            {"name": "キノコ", "quantity": 200, "unit": "g"},
            {"name": "生クリーム", "quantity": 200, "unit": "ml"},
        ],
        "steps": [
            "鶏肉を表面の色が変わるまで焼いて取り出す",
            "キノコを汁が出るまで炒める",
            "生クリームと鶏肉を加えて20分煮込む",
        ],
        "nutrition": {"kcal": 420, "protein": 36, "fat": 24, "carb": 8, "salt": 1.2, "veg_score": 1},
    },
    # スペイン
    {
        "title": "ニンニクエビ",
        "region": "スペイン",
        "description": "エビをニンニクとオリーブオイルで炒める",
        "ingredients": [
            {"name": "エビ", "quantity": 300, "unit": "g"},
            {"name": "ニンニク", "quantity": 6, "unit": "片"},
            {"name": "オリーブオイル", "quantity": 3, "unit": "大さじ"},
        ],
        "steps": [
            "ニンニクを切る",
            "オリーブオイルでニンニクを炒める",
            "エビを加えて手早く炒める",
        ],
        "nutrition": {"kcal": 280, "protein": 32, "fat": 12, "carb": 4, "salt": 1.3, "veg_score": 0},
    },
    {
        "title": "スペイン式オムレツ",
        "region": "スペイン",
        "description": "ジャガイモ入りの厚焼きオムレツ",
        "ingredients": [
            {"name": "鶏卵", "quantity": 4, "unit": "個"},
            {"name": "ジャガイモ", "quantity": 300, "unit": "g"},
        ],
        "steps": [
            "ジャガイモを薄く切り、少し固さが残る程度まで煮込む",
            "卵液とジャガイモを混ぜる",
            "両面がカリカリになるまで焼く",
        ],
        "nutrition": {"kcal": 320, "protein": 14, "fat": 14, "carb": 36, "salt": 1.0, "veg_score": 0},
    },
    {
        "title": "簡易シーフードライス",
        "region": "スペイン",
        "description": "冷凍シーフードで作る簡単なパエリア",
        "ingredients": [
            {"name": "米", "quantity": 300, "unit": "g"},
            {"name": "冷凍シーフード", "quantity": 200, "unit": "g"},
        ],
        "steps": [
            "米を少し透き通るまで炒める",
            "出汁とシーフードを加える",
            "中火で米に火が通るまで煮込む",
        ],
        "nutrition": {"kcal": 420, "protein": 28, "fat": 8, "carb": 56, "salt": 1.6, "veg_score": 0},
    },
    # メキシコ
    {
        "title": "タコス",
        "region": "メキシコ",
        "description": "どう包んでも美味しい",
        "ingredients": [
            {"name": "トルティーヤ", "quantity": 6, "unit": "枚"},
            {"name": "肉", "quantity": 250, "unit": "g"},
            {"name": "野菜", "quantity": 200, "unit": "g"},
        ],
        "steps": [
            "肉を炒めて調味する",
            "野菜を細切りにする",
            "肉と野菜をトルティーヤに包む",
        ],
        "nutrition": {"kcal": 380, "protein": 20, "fat": 12, "carb": 48, "salt": 1.8, "veg_score": 1},
    },
    {
        "title": "メキシカンチキンロール",
        "region": "メキシコ",
        "description": "鶏肉をトルティーヤで巻く",
        "ingredients": [
            {"name": "鶏肉", "quantity": 300, "unit": "g"},
            {"name": "トルティーヤ", "quantity": 4, "unit": "枚"},
        ],
        "steps": [
            "鶏肉を炒めて完全に火を通す",
            "トルティーヤを広げて鶏肉をのせる",
            "巻く",
        ],
        "nutrition": {"kcal": 340, "protein": 28, "fat": 10, "carb": 40, "salt": 1.2, "veg_score": 0},
    },
    {
        "title": "メキシカンビーフライス",
        "region": "メキシコ",
        "description": "スパイスで炒めた牛肉をのせるご飯",
        "ingredients": [
            {"name": "牛肉", "quantity": 300, "unit": "g"},
            {"name": "米", "quantity": 2, "unit": "杯"},
            {"name": "スパイス", "quantity": 2, "unit": "大さじ"},
        ],
        "steps": [
            "牛肉を色が変わるまで炒める",
            "スパイスを加えて香りを出す",
            "ご飯にのせる",
        ],
        "nutrition": {"kcal": 520, "protein": 32, "fat": 18, "carb": 56, "salt": 1.6, "veg_score": 0},
    },
    {
        "title": "スパイシーコーンサラダ",
        "region": "メキシコ",
        "description": "爽やかな付け合わせ",
        "ingredients": [
            {"name": "トウモロコシ", "quantity": 200, "unit": "g"},
            {"name": "コチュジャン", "quantity": 1, "unit": "大さじ"},
        ],
        "steps": [
            "トウモロコシを茹でて水を切る",
            "コチュジャンと混ぜる",
            "冷やして食べる",
        ],
        "nutrition": {"kcal": 160, "protein": 4, "fat": 4, "carb": 28, "salt": 1.0, "veg_score": 1},
    },
    # アメリカ
    {
        "title": "ハンバーガー",
        "region": "アメリカ",
        "description": "牛肉のハンバーグを焼いてパンに挟む",
        "ingredients": [
            {"name": "牛肉", "quantity": 200, "unit": "g"},
            {"name": "パン", "quantity": 2, "unit": "枚"},
        ],
        "steps": [
            "牛肉でハンバーグを作る",
            "両面がカリカリになるまで焼く",
            "パンに挟む",
        ],
        "nutrition": {"kcal": 480, "protein": 28, "fat": 20, "carb": 40, "salt": 1.4, "veg_score": 0},
    },
    {
        "title": "フライドチキン",
        "region": "アメリカ",
        "description": "外がカリッと中がジューシー",
        "ingredients": [
            {"name": "鶏肉", "quantity": 400, "unit": "g"},
            {"name": "小麦粉", "quantity": 150, "unit": "g"},
        ],
        "steps": [
            "鶏肉を切る",
            "小麦粉をつけて揚げる",
            "油を切る",
        ],
        "nutrition": {"kcal": 520, "protein": 36, "fat": 26, "carb": 24, "salt": 1.3, "veg_score": 0},
    },
    {
        "title": "チーズマカロニ",
        "region": "アメリカ",
        "description": "マカロニをチーズソースであえる",
        "ingredients": [
            {"name": "マカロニ", "quantity": 300, "unit": "g"},
            {"name": "チーズ", "quantity": 200, "unit": "g"},
        ],
        "steps": [
            "マカロニをアルデンテに茹でる",
            "バターと牛乳でチーズを溶かす",
            "マカロニと混ぜ合わせる",
        ],
        "nutrition": {"kcal": 520, "protein": 18, "fat": 20, "carb": 64, "salt": 1.2, "veg_score": 0},
    },
    {
        "title": "簡易焼きリブ",
        "region": "アメリカ",
        "description": "オーブンで焼くスペアリブ",
        "ingredients": [
            {"name": "スペアリブ", "quantity": 600, "unit": "g"},
            {"name": "ソース", "quantity": 4, "unit": "大さじ"},
        ],
        "steps": [
            "スペアリブにソースを塗る",
            "200度のオーブンで30分焼く",
            "裏返して火が通るまで焼く",
        ],
        "nutrition": {"kcal": 580, "protein": 40, "fat": 36, "carb": 12, "salt": 1.8, "veg_score": 0},
    },
    # タイ
    {
        "title": "バジル豚挽き肉",
        "region": "タイ",
        "description": "豚ひき肉をバジルと炒めるタイ料理（ガパオ）",
        "ingredients": [
            {"name": "豚ひき肉", "quantity": 300, "unit": "g"},
            {"name": "バジル", "quantity": 20, "unit": "g"},
        ],
        "steps": [
            "豚ひき肉を炒めて完全に火を通す",
            "バジルの葉を加えて手早く炒め、香りを出す",
            "ご飯にのせる",
        ],
        "nutrition": {"kcal": 320, "protein": 28, "fat": 14, "carb": 24, "salt": 1.5, "veg_score": 1},
    },
    {
        "title": "トムヤムスープ",
        "region": "タイ",
        "description": "エビ入りの酸っぱくて辛いスープ",
        "ingredients": [
            {"name": "エビ", "quantity": 250, "unit": "g"},
            {"name": "トムヤムスープの素", "quantity": 1, "unit": "パック"},
        ],
        "steps": [
            "出汁を沸騰させてスープの素を加える",
            "エビを加えて色が変わるまで煮る",
            "味を調える",
        ],
        "nutrition": {"kcal": 240, "protein": 24, "fat": 6, "carb": 12, "salt": 2.0, "veg_score": 1},
    },
    {
        "title": "タイ風炒飯",
        "region": "タイ",
        "description": "スパイスで香りをつけた炒飯",
        "ingredients": [
            {"name": "米飯", "quantity": 2, "unit": "杯"},
            {"name": "鶏卵", "quantity": 1, "unit": "個"},
            {"name": "スパイス", "quantity": 2, "unit": "大さじ"},
        ],
        "steps": [
            "卵を半熟まで炒めて取り出す",
            "ご飯を手早く炒めてスパイスを加える",
            "卵を戻して混ぜ合わせる",
        ],
        "nutrition": {"kcal": 420, "protein": 14, "fat": 12, "carb": 64, "salt": 1.4, "veg_score": 1},
    },
    {
        "title": "グリーンカレー",
        "region": "タイ",
        "description": "カレーペーストとココナッツミルクで煮る鶏肉のカレー",
        "ingredients": [
            {"name": "カレーペースト", "quantity": 3, "unit": "大さじ"},
            {"name": "鶏肉", "quantity": 300, "unit": "g"},
        ],
        "steps": [
            "カレーペーストを香りが出るまで炒める",
            "鶏肉を加えて炒める",
            "ココナッツミルクを加えて20分煮込む",
        ],
        "nutrition": {"kcal": 380, "protein": 28, "fat": 18, "carb": 24, "salt": 1.6, "veg_score": 1},
    },
    # その他の国
    {
        "title": "ベトナム焼きそば",
        "region": "ベトナム",
        "description": "卵ともやしの焼きそば",
        "ingredients": [
            {"name": "焼きそば麺", "quantity": 300, "unit": "g"},
            {"name": "鶏卵", "quantity": 2, "unit": "個"},
            {"name": "もやし", "quantity": 100, "unit": "g"},
        ],
        "steps": [
            "卵を半熟まで炒めて取り出す",
            "焼きそば麺を炒めてほぐす",
            "もやしと卵を加えて手早く混ぜ合わせる",
        ],
        "nutrition": {"kcal": 360, "protein": 14, "fat": 10, "carb": 52, "salt": 1.2, "veg_score": 1},
    },
    {
        "title": "海南鶏飯",
        "region": "シンガポール/マレーシア",
        "description": "鶏をゆでたスープで米を炊く",
        "ingredients": [
            {"name": "鶏もも肉", "quantity": 500, "unit": "g"},
            {"name": "米", "quantity": 2, "unit": "杯"},
        ],
        "steps": [
            "鶏もも肉を出汁で煮込む",
            "鶏のスープで米を炊く",
            "鶏肉を切ってご飯にのせる",
        ],
        "nutrition": {"kcal": 480, "protein": 36, "fat": 16, "carb": 48, "salt": 1.4, "veg_score": 0},
    },
    {
        "title": "シンガポール風焼きビーフン",
        "region": "シンガポール",
        "description": "カレー粉で炒めるビーフン",
        "ingredients": [
            {"name": "ビーフン", "quantity": 300, "unit": "g"},
            {"name": "カレー粉", "quantity": 2, "unit": "大さじ"},
        ],
        "steps": [
            "カレー粉を香りが出るまで炒める",
            "ビーフンをほぐしてカレー粉と混ぜる",
            "手早く炒める",
        ],
        "nutrition": {"kcal": 380, "protein": 12, "fat": 12, "carb": 56, "salt": 1.3, "veg_score": 0},
    },
    {
        "title": "インドバターチキン",
        "region": "インド",
        "description": "バターで溶かしたカレールーで鶏肉を煮込む",
        "ingredients": [
            {"name": "鶏肉", "quantity": 400, "unit": "g"},
            {"name": "カレールー", "quantity": 2, "unit": "個"},
        ],
        "steps": [
            "鶏肉を表面の色が変わるまで炒めて取り出す",
            "カレールーをバターで溶かす",
            "鶏肉を戻して20分煮込む",
        ],
        "nutrition": {"kcal": 420, "protein": 32, "fat": 20, "carb": 18, "salt": 1.4, "veg_score": 0},
    },
    {
        "title": "ドイツソーセージ＆ジャガイモ",
        "region": "ドイツ",
        "description": "ドイツの家庭料理",
        "ingredients": [
            {"name": "ソーセージ", "quantity": 300, "unit": "g"},
            {"name": "ジャガイモ", "quantity": 400, "unit": "g"},
        ],
        "steps": [
            "ジャガイモを茹でて切る",
            "ソーセージを両面がカリカリになるまで焼く",
            "混ぜ合わせる",
        ],
        "nutrition": {"kcal": 420, "protein": 22, "fat": 18, "carb": 40, "salt": 1.6, "veg_score": 0},
    },
]
