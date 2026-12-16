#!/bin/sh

# Garantir que o banco esteja saúdavel antes de subir a API
if [ "$WAIT_FOR_DB" = 1 ]; then
  echo "Waiting for database..."

  while ! nc -z "$DB_HOST" "$DB_PORT"; do
    sleep 0.1
  done

  echo "database started"
fi

### START API
cd src/

echo "Waiting for migrations ..."
alembic upgrade head

echo "Waiting for start app ..."
uvicorn hairflow.main:app --host 0.0.0.0 --port 3000 --reload
