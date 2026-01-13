@echo off
echo Running Django Migrations...
cd /d %~dp0
.\venv\Scripts\python.exe manage.py migrate
echo.
echo Migrations complete!
pause

