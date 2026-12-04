@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Servidor TCP de SimOS - puerto 5050
echo Mantenga esta ventana abierta mientras prueba el modulo 7.
where py >nul 2>nul
if %errorlevel%==0 (
    py servidor.py
) else (
    python servidor.py
)
pause
