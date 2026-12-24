# AI 冷蔵庫システム（食材・レシピ管理アプリ）

**日本語** | [English](README.en.md) | [中文](README.zh-CN.md)

写真から AI が食材を認識して在庫に登録し、手持ちの食材で作れるレシピを提案する Web アプリ。**HAL EVENT WEEK 銅賞（2026.03）**

デモ：<https://fridge.masteren.cloud/>

<img src="docs/images/demo.jpg" alt="写真から食材を認識し、在庫に登録してレシピを提案する画面" width="720">

## 技術

| | |
| --- | --- |
| バックエンド | Python / Flask 3 / SQLite |
| AI | OpenAI Responses API（`gpt-6-luna`、画像入力 + Structured Outputs） |
| フロント | Jinja2、CSS、JavaScript（PC / スマホ専用画面） |
| インフラ | Ubuntu / nginx / gunicorn（Tencent Cloud） |

## 工夫した点

- AI の出力を JSON スキーマで固定し、形式のぶれをなくした
- デモ画像の認識結果を SHA-256 でキャッシュし、API を呼ばずに即答
- 手持ち食材との一致率と栄養スコアでレシピを SSS〜C にランク付け

## 起動

```bash
cd public/fridge
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY=sk-... FLASK_SECRET_KEY=任意の文字列
python -c "import db; db.init_db(); db.seed_data()"   # 初回のみ
python app.py                                          # http://localhost:5000
```

デバッガは既定で無効です。開発中に使う場合だけ `FLASK_DEBUG=1 python app.py` で起動します。

## テスト

```bash
# リポジトリのルートで実行
pip install pytest
python -m pytest tests -q
```

DB は一時ファイルを使い、OpenAI API は呼びません。push と pull request のたびに GitHub Actions（`.github/workflows/test.yml`）でも実行します。

## ライセンス

[MIT](LICENSE)（ソースコードのみ。`public/fridge/static/` などの画像・デモデータは対象外）
