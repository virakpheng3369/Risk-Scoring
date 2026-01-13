@echo off
echo Loading Sample Data...
cd /d %~dp0
.\venv\Scripts\python.exe manage.py load_sample_data
echo.
echo Data loading complete!
pause

