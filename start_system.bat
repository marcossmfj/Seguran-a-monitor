@echo off
echo ========================================================
echo SURFACEGUARD AI - SISTEMA DE INTELIGÊNCIA OFENSIVA 2.0
echo ========================================================
echo.
echo Verificando dependências locais...
echo Verifique se o REDIS-SERVER está rodando na porta 6379!
echo.
pause

start cmd /c "run_backend.bat"
timeout /t 5
start cmd /c "run_frontend.bat"

echo Sistema Inicializado. 
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
pause
