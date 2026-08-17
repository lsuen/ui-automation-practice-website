"""
ChromeDriver 自动下载脚本
支持 Windows/macOS/Linux 系统
提供官方地址和国内加速镜像
"""
import os
import sys
import platform
import subprocess
from pathlib import Path


def get_chrome_version():
    """获取 Chrome 浏览器版本"""
    system = platform.system()
    
    try:
        if system == "Windows":
            # Windows: 从注册表读取
            import winreg
            key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                r"Software\Google\Chrome\BLBeacon"
            )
            version = winreg.QueryValueEx(key, "version")[0]
            return version.split('.')[0]
        
        elif system == "Darwin":  # macOS
            result = subprocess.run(
                ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--version'],
                capture_output=True, text=True
            )
            return result.stdout.strip().split()[-1].split('.')[0]
        
        elif system == "Linux":
            result = subprocess.run(
                ['google-chrome', '--version'],
                capture_output=True, text=True
            )
            return result.stdout.strip().split()[-1].split('.')[0]
    
    except Exception as e:
        print(f"⚠️  无法自动检测 Chrome 版本: {e}")
        return None


def download_chromedriver_official():
    """从官方地址下载 ChromeDriver"""
    chrome_version = get_chrome_version()
    
    print("=" * 70)
    print("📥 ChromeDriver 下载指南")
    print("=" * 70)
    
    if chrome_version:
        print(f"\n✅ 检测到 Chrome 版本: {chrome_version}")
    else:
        print("\n⚠️  未能检测到 Chrome 版本，请手动确认")
    
    print("\n【方式一】使用 webdriver-manager（推荐）⭐")
    print("-" * 70)
    print("这是最简单的方式，自动管理驱动版本")
    print("\n安装命令:")
    print("  pip install webdriver-manager")
    print("\n使用示例:")
    print("""
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    from webdriver_manager.chrome import ChromeDriverManager
    
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    """)
    
    print("\n【方式二】手动下载 - 官方地址")
    print("-" * 70)
    print("1. 打开 Chrome 浏览器，访问: chrome://settings/help")
    print("2. 查看 Chrome 版本号（例如: 120.0.6099.130）")
    print("3. 访问 ChromeDriver 下载页面:")
    print("   🌐 官方地址: https://googlechromelabs.github.io/chrome-for-testing/")
    print("   🌐 备用地址: https://chromedriver.chromium.org/downloads")
    print("\n4. 根据您的系统和 Chrome 版本下载对应的驱动")
    print("   - Windows: chromedriver-win64.zip")
    print("   - macOS (Intel): chromedriver-mac-x64.zip")
    print("   - macOS (Apple Silicon): chromedriver-mac-arm64.zip")
    print("   - Linux: chromedriver-linux64.zip")
    
    print("\n【方式三】国内加速镜像（如果官方访问慢）")
    print("-" * 70)
    print("🇨🇳 淘宝镜像: https://npmmirror.com/mirrors/chromedriver/")
    print("🇨🇳 华为镜像: https://mirrors.huaweicloud.com/chromedriver/")
    print("\n选择与您的 Chrome 版本最接近的驱动下载")
    
    print("\n【配置说明】")
    print("-" * 70)
    print("下载后解压，将 chromedriver.exe (Windows) 或 chromedriver (macOS/Linux)")
    print("放到以下任一位置:")
    print("  1. Python 安装目录（推荐）")
    print("  2. 项目目录下")
    print("  3. 系统 PATH 环境变量包含的目录")
    
    print("\n【验证安装】")
    print("-" * 70)
    print("在命令行执行:")
    print("  chromedriver --version")
    print("或运行测试脚本 test_driver.py")
    
    print("\n" + "=" * 70)
    print("💡 提示: 推荐使用方式一（webdriver-manager），全自动管理版本")
    print("=" * 70)


def create_test_script():
    """创建测试脚本"""
    test_code = '''"""
ChromeDriver 测试脚本
验证驱动是否正确配置
"""
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time


def test_chrome():
    """测试 Chrome 浏览器"""
    print("🚀 正在启动 Chrome 浏览器...")
    
    # 配置 Chrome 选项
    chrome_options = Options()
    # chrome_options.add_argument('--headless')  # 无头模式（可选）
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--no-sandbox')
    
    try:
        # 方式一：使用 webdriver-manager（需要先安装: pip install webdriver-manager）
        try:
            from selenium.webdriver.chrome.service import Service
            from webdriver_manager.chrome import ChromeDriverManager
            
            driver = webdriver.Chrome(
                service=Service(ChromeDriverManager().install()),
                options=chrome_options
            )
            print("✅ 使用 webdriver-manager 成功加载驱动")
        
        except ImportError:
            # 方式二：直接使用（需要确保 chromedriver 在 PATH 中）
            driver = webdriver.Chrome(options=chrome_options)
            print("✅ 直接加载 Chrome 驱动成功")
        
        # 访问测试网站
        print("\\n🌐 正在访问本地测试网站...")
        driver.get("http://www.sun.com")
        # 或使用: driver.get("http://127.0.0.1:5000")
        
        time.sleep(2)
        
        # 验证页面标题
        print(f"✅ 页面标题: {driver.title}")
        print(f"✅ 当前 URL: {driver.current_url}")
        
        # 截图
        driver.save_screenshot("test_result.png")
        print("✅ 截图已保存: test_result.png")
        
        print("\\n🎉 Chrome 驱动配置成功！")
        return True
        
    except Exception as e:
        print(f"\\n❌ 测试失败: {e}")
        print("\\n💡 解决方案:")
        print("  1. 检查 Chrome 浏览器是否已安装")
        print("  2. 运行 download_chromedriver.py 获取驱动")
        print("  3. 确保驱动版本与 Chrome 版本匹配")
        return False
        
    finally:
        if 'driver' in locals():
            driver.quit()
            print("\\n👋 浏览器已关闭")


if __name__ == "__main__":
    test_chrome()
'''
    
    with open("test_driver.py", "w", encoding="utf-8") as f:
        f.write(test_code)
    
    print("\n✅ 已创建测试脚本: test_driver.py")
    print("   运行: python test_driver.py")


if __name__ == "__main__":
    download_chromedriver_official()
    print()
    create_test_script()
