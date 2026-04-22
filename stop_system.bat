@echo off
echo ==========================================
echo    PARANDO SURFACEGUARD AI...
echo ==========================================
echo.

:: Parar e remover containers
docker-compose down

echo.
echo [!] Sistema parado e containers removidos.
echo.
pause
