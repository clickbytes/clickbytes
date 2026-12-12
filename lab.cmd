@echo off
python -B -X utf8 "%~dp0scripts\lab_cli.py" %*
exit /b %errorlevel%
