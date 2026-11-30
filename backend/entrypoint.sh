#!/bin/sh
set -e

echo "执行数据库迁移..."
alembic upgrade head

echo "启动 FastAPI 服务..."
exec uvicorn app.main:app --host 0.0.0.0 --port 8000
