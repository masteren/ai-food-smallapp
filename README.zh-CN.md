# AI 冰箱系统（食材・菜谱管理应用）

[日本語](README.md) | [English](README.en.md) | **中文**

只要拍一张冰箱或购物袋的照片，AI 就会识别食材并登记到库存，
再结合营养均衡，推荐用现有食材就能做的菜谱。

**HAL EVENT WEEK 铜奖（2026.03）**

演示：<https://fridge.masteren.cloud/>

<img src="docs/images/demo.jpg" alt="从照片识别食材、登记库存并推荐菜谱的画面" width="720">

## 主题

目标是用一张照片解决「不知道冰箱里有什么」「食材用不完只能扔掉」这类日常烦恼。
库存登记用图像识别代替手动输入，让人更容易坚持使用。

## 主要功能

- **从照片识别食材** … 上传照片后，OpenAI 的 Vision 模型以 JSON 返回食材名称、数量和单位。
  识别结果可以在页面上修改后再存入库存。
- **库存管理** … 添加、编辑、删除食材。7 天内到期的食材会显示在通知里。
- **菜谱推荐** … 已登记的菜谱（初始 50 道，演示环境 70 道）按与现有食材的匹配率和营养分数
  评级（SSS〜C）显示，还能按「低脂」等目的筛选。
- **菜谱编辑** … 在页面上编辑食材、步骤和营养值（kcal / 蛋白质 / 脂肪 / 碳水化合物）。
- **烹饪记录与营养** … 记录「做过了」，统计本周的烹饪记录和蛋白质摄入量。
- **手机适配** … 自动识别手机访问，切换到专用页面（`/m/...`）。
  也提供给 Android 应用使用的 JSON API。

## 技术栈

| 分类 | 使用技术 |
| --- | --- |
| 后端 | Python / Flask 3 |
| 数据库 | SQLite |
| AI | OpenAI Responses API（`gpt-4.1-mini`，图片输入 + Structured Outputs） |
| 前端 | Jinja2 模板、CSS、JavaScript |
| 基础设施 | Ubuntu / nginx / gunicorn / Let's Encrypt（腾讯云） |

## 文件结构

应用本体在 `public/fridge/` 下。

| 文件 | 作用 |
| --- | --- |
| `app.py` | 路由、菜谱评级、演示缓存等 |
| `db.py` | 表定义和 SQL，数据库访问全部集中在这里 |
| `services/openai_vision.py` | 调用 OpenAI API 识别食材 |
| `recipes_data.py` | 菜谱初始数据（50 道） |
| `templates/` | 电脑端页面（Jinja2） |
| `templates/mobile/` | 手机端页面 |
| `static/` | CSS、图片、手机端 JS、演示用示例图片 |

## 启动步骤

```bash
cd public/fridge

python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt gunicorn

# 环境变量（必需）
export OPENAI_API_KEY=sk-...
export FLASK_SECRET_KEY=任意随机字符串

# 仅第一次：导入菜谱初始数据
python -c "import db; db.init_db(); db.seed_data()"

# 启动
python app.py
```

在浏览器打开 <http://localhost:5000>，注册用户后即可使用。

- `db.sqlite3` 会自动生成（不纳入 Git 管理）。
- 没有设置 `FLASK_SECRET_KEY` 时启动会报错（出于安全考虑，不设默认值）。
- 正式环境用 gunicorn + nginx 运行。

## 页面

| URL | 内容 |
| --- | --- |
| `/` | 启动页 |
| `/auth` | 登录・注册 |
| `/home` | 首页：库存数量、即将到期的食材、推荐菜谱 |
| `/recognize` | 从照片识别食材并登记到库存 |
| `/pantry` | 库存列表・编辑 |
| `/recipes` | 菜谱列表（带评级、可按目的筛选） |
| `/recipes/<id>` | 菜谱详情・编辑・记录「做过了」 |
| `/nutrition` | 营养统计 |
| `/notifications` | 保质期提醒 |
| `/m/...` | 以上页面的手机版 |

## 设计亮点

### 用 JSON Schema 固定 AI 的输出

直接使用 Vision 模型的回答，格式每次都会有些变化。
通过 OpenAI 的 Structured Outputs（`json_schema`，`strict: true`），
把 `name`（日文名）、`name_en`、`quantity`、`unit`、`confidence` 的格式固定下来。
超时和非 JSON 的回答分别用专门的异常类处理，页面上能显示错误。

### 缓存演示图片的结果

展会上同一批示例图片会被反复使用。以图片的 SHA-256 哈希为键，把识别结果保存到文件，
第二次起不调用 API、直接返回结果。响应更快，也能控制 API 费用。

### 菜谱评级

把与现有食材的匹配率（最高 60 分）和营养分数（根据蛋白质、蔬菜、热量、脂肪，最高 40 分）相加，
分 SSS〜C 六个等级显示。缺少的必需食材越多扣分越多，所以「现在马上能做的菜谱」会排在前面。

### 电脑端和手机端自动切换

优先用 Client Hints（`Sec-CH-UA-Mobile`）判断，不支持的浏览器再用 User-Agent 判断。
手机上显示便于单手操作的专用布局。

### 安全

- 密码用 `pbkdf2:sha256` 哈希后保存。注册时要求 10 位以上，并包含大写、小写、数字和符号。
- API Key 和会话密钥从环境变量读取，不写进代码或仓库。
- SQL 的值全部通过占位符（`?`）传入。

## 许可证

[MIT License](LICENSE) 只适用于源代码，`public/fridge/static/` 等处的图片和演示数据不在范围内。
