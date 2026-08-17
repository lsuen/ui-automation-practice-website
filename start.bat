@echo off
chcp 65001 >nul
title UI自动化测试网站 - 启动器
echo ========================================
echo   正在启动图形界面...
echo ========================================
python launcher.py
if errorlevel 1 (
    echo.
    echo [错误] 启动失败，请检查是否已安装依赖
    echo 运行 install.bat 进行安装
    pause
)
