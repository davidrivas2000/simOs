@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
    py -m unittest discover -s tests -v
    py generar_evidencias.py
) else (
    python -m unittest discover -s tests -v
    python generar_evidencias.py
)
echo.
echo Revise docs\evidencias.txt
pause
