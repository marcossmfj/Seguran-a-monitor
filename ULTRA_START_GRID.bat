@echo off
TITLE SURFACEGUARD AI v2.0 - OFFENSIVE GRID DEPLOY
COLOR 0B

echo.
echo  ########################################################
echo  #                                                      #
echo  #          SURFACEGUARD AI - OFFENSIVE GRID            #
echo  #             [ VERSION 2.0 - CYBER-DARK ]             #
echo  #                                                      #
echo  ########################################################
echo.

:: 1. Verificação de Pré-requisitos
echo [+] Verificando ambiente...
where redis-server >nul 2>nul
if %errorlevel% neq 0 (
    echo [!] AVISO: Redis-server nao encontrado no PATH. 
    echo [!] Certifique-se de que o Redis esta rodando na porta 6379.
    pause
)

:: 2. Limpeza de processos antigos (Opcional, para evitar conflitos de porta)
echo [+] Limpando sessoes residuais...
taskkill /f /im python.exe /t >nul 2>nul
taskkill /f /im node.exe /t >nul 2>nul

:: 3. Inicialização do Backend & Attack Engines
echo [+] Iniciando Core API (Port 8000)...
cd backend
start "SG_API" cmd /k "venv\Scripts\activate && uvicorn app.main:app --reload --port 8000"

timeout /t 3 >nul
echo [+] Iniciando Celery Worker (Parallel Engines)...
start "SG_WORKER" cmd /k "venv\Scripts\activate && celery -A app.worker.celery_app worker --loglevel=info -Q scans -P solo"

timeout /t 2 >nul
echo [+] Iniciando Celery Beat (Continuous Watch)...
start "SG_BEAT" cmd /k "venv\Scripts\activate && celery -A app.worker.celery_app beat --loglevel=info"

:: 4. Inicialização do Frontend
echo [+] Iniciando Cyber-Dark UI (Port 3000)...
cd ../frontend
start "SG_FRONTEND" cmd /k "npm run dev"

:: 5. Deploy no Navegador
echo [+] Aguardando estabilizacao dos tuneis...
timeout /t 8 >nul
echo [+] Abrindo Centro de Comando: http://localhost:3000/dashboard
start http://localhost:3000/dashboard

echo.
echo  [!] GRID OPERALIONAL! 
echo  [!] Todos os logs estao sendo capturados nos terminais individuais.
echo  [!] Mantenha esta janela aberta para monitorar o status global.
echo.
pause
