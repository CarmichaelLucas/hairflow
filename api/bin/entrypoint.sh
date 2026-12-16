#!/bin/sh

cd src/

echo "Waiting for migrations ..."
alembic upgrade head

echo "Waiting for start app ..."
uvicorn hairflow.main:app --host 0.0.0.0 --port 3000 --reload
