@echo off
echo Iniciando Backend e Worker...
cd backend
set DATABASE_URL=postgresql://postgres:postgres@localhost:5432/surfaceguard
start cmd /k "venv\Scripts\activate && uvicorn app.main:app --reload --port 8000"
start cmd /k "venv\Scripts\activate && celery -A app.worker.celery_app worker --loglevel=info -Q scans -P solo"
cd ..
