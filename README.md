# 热心市民洗车中心

一个基于 FastAPI、SQLite、SQLAlchemy 和 Jinja2 的洗车预约管理项目。用户可以在浏览器中查看服务分类、套餐分级并提交预约，管理员可以在后台查看订单并更新状态。

## 技术栈

- Python 3.12
- FastAPI
- SQLite
- SQLAlchemy
- Jinja2
- Uvicorn

## 项目结构

```text
app/
├─ main.py                 # FastAPI 入口
├─ config.py               # 项目配置
├─ database.py             # 数据库连接
├─ models.py               # SQLAlchemy 数据模型
├─ schemas.py              # Pydantic 数据结构
├─ crud.py                 # 数据库操作
├─ seed.py                 # 初始化演示数据
├─ routers/
│  ├─ api.py               # JSON API
│  ├─ pages.py             # 前台页面
│  └─ admin.py             # 后台页面
├─ templates/              # Jinja2 页面模板
└─ static/                 # CSS、图片、脚本等静态资源
```

## 本地运行

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

浏览器访问：

```text
http://127.0.0.1:8000
```

后台入口：

```text
http://127.0.0.1:8000/admin
```

API 文档：

```text
http://127.0.0.1:8000/docs
```

## 数据库

项目使用 SQLite。首次启动时会自动创建：

```text
data/carwash.db
```

并写入服务分类、套餐分级和演示管理员账号数据。

## PythonAnywhere 部署提示

上传代码后，在 PythonAnywhere 创建虚拟环境并安装依赖：

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

ASGI 启动命令可参考：

```bash
/home/YOURUSERNAME/rexin-carwash/.venv/bin/uvicorn \
  --app-dir /home/YOURUSERNAME/rexin-carwash \
  --uds ${DOMAIN_SOCKET} \
  app.main:app
```

将 `YOURUSERNAME` 和项目目录替换成自己的实际路径。
