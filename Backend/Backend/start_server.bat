@echo off
echo Starting Django Backend Server...
cd /d %~dp0
.\venv\Scripts\python.exe manage.py runserver
pause

