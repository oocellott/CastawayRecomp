@echo off
setlocal
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0scripts\castaway.ps1" -Action Build %*
if errorlevel 1 (pause & exit /b 1)
