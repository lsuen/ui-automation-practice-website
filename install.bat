@echo off
chcp 65001 >nul
echo ========================================
echo   UI自动化测试网站 - 快速安装脚本
echo ========================================
echo.

REM 检查 Python 是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到 Python，请先安装 Python 3.7+
    pause
    exit /b 1
)

echo [1/3] 检测到 Python 环境 ✓
python --version
echo.

REM 安装依赖
echo [2/3] 正在安装依赖包...
pip install -r requirements.txt
if errorlevel 1 (
    echo [错误] 依赖安装失败
    pause
    exit /b 1
)
echo [✓] 依赖安装完成
echo.

REM 提示下一步
echo [3/3] 安装完成！
echo.
echo ========================================
echo   下一步操作：
echo ========================================
echo.
echo 方式1（推荐）: 运行图形启动器
echo   python launcher.py
echo.
echo 方式2: 直接启动 Flask
echo   python app.py
echo.
echo ========================================
echo.
pause
