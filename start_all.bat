@echo off
echo ========================================================
echo SURFACEGUARD AI v2.0 - STARTING OFFENSIVE GRID
echo ========================================================
echo.
set DATABASE_URL=postgresql://postgres:postgres@localhost:5432/surfaceguard

echo [0/4] Inicializando Banco de Dados...
cd backend
venv\Scripts\python init_db.py

echo [1/4] Iniciando Backend API (FastAPI)...
start cmd /k "venv\Scripts\activate && uvicorn app.main:app --reload --port 8000"

echo [2/4] Iniciando Celery Worker (Attack Engines)...
start cmd /k "venv\Scripts\activate && celery -A app.worker.celery_app worker --loglevel=info -Q scans -P solo"

echo [3/4] Iniciando Celery Beat (Continuous Watch)...
start cmd /k "venv\Scripts\activate && celery -A app.worker.celery_app beat --loglevel=info"

echo [4/4] Iniciando Frontend (Cyber-Dark UI)...
cd ../frontend
start cmd /k "npm run dev"

echo.
echo Grid Ativo!
echo Dashboard: http://localhost:3000
echo API Docs: http://localhost:8000/docs
echo.
pause
