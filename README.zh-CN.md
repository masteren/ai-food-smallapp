# AI 冰箱系统（食材・菜谱管理应用）

[日本語](README.md) | [English](README.en.md) | **中文**

拍照后由 AI 识别食材、登记到库存，并推荐用现有食材能做的菜谱的 Web 应用。**HAL EVENT WEEK 铜奖（2026.03）**

演示：<https://fridge.masteren.cloud/>

<img src="docs/images/demo.jpg" alt="拍照识别食材并推荐菜谱的画面" width="720">

## 技术

| | |
| --- | --- |
| 后端 | Python / Flask 3 / SQLite |
| AI | OpenAI Responses API（`gpt-6-luna`，图片输入 + Structured Outputs） |
| 前端 | Jinja2、CSS、JavaScript（电脑 / 手机专用页面） |
| 基础设施 | Ubuntu / nginx / gunicorn（腾讯云） |

## 亮点

- 用 JSON Schema 固定 AI 输出，格式不再飘
- 演示图片的识别结果按 SHA-256 缓存，不调 API 直接返回
- 按食材匹配率和营养分数给菜谱评 SSS〜C 级

## 启动

```bash
cd public/fridge
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY=sk-... FLASK_SECRET_KEY=任意随机字符串
python -c "import db; db.init_db(); db.seed_data()"   # 仅第一次
python app.py                                          # http://localhost:5000
```

调试器默认关闭。只在开发时需要的话，用 `FLASK_DEBUG=1 python app.py` 启动。

## 测试

```bash
# 在仓库根目录执行
pip install pytest
python -m pytest tests -q
```

测试使用临时数据库文件，不会调用 OpenAI API。每次 push 和 pull request 时 GitHub Actions（`.github/workflows/test.yml`）也会运行。

## 许可证

[MIT](LICENSE)（仅源代码；`public/fridge/static/` 等处的图片和演示数据不在范围内）
