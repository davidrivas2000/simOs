@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ============================================
echo         SIMOS - SIMULADOR EDUCATIVO
 echo ============================================
where py >nul 2>nul
if %errorlevel%==0 (
    py main.py
) else (
    python main.py
)
echo.
echo La ejecucion de SimOS ha finalizado.
pause
