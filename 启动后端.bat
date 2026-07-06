@echo off
chcp 65001 >nul
echo 正在启动后端服务...
cd /d "%~dp0baby_growth_api"
python start.py
pause
