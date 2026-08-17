"""
快速测试脚本 - 验证所有页面是否可访问
运行此脚本前请确保 Flask 服务已启动
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import sys


# 测试配置
BASE_URL = "http://127.0.0.1:5000"

# 要测试的页面列表
PAGES = [
    ("/", "首页"),
    ("/login", "登录页"),
    ("/frames", "iframe演示"),
    ("/alerts", "弹窗演示"),
    ("/dropdown", "下拉框演示"),
    ("/mouse-keyboard", "鼠标键盘演示"),
    ("/windows", "多窗口演示"),
    ("/elements", "元素定位练习"),
]


def test_pages():
    """测试所有页面是否可访问"""
    print("=" * 70)
    print("🧪 UI自动化测试网站 - 页面可访问性测试")
    print("=" * 70)
    print()
    
    driver = None
    passed = 0
    failed = 0
    
    try:
        # 创建浏览器驱动
        print("正在启动浏览器...")
        driver = webdriver.Chrome()
        driver.implicitly_wait(10)
        print("✅ 浏览器启动成功\n")
        
        for path, name in PAGES:
            url = f"{BASE_URL}{path}"
            print(f"测试: {name:20} | {url}")
            
            try:
                driver.get(url)
                
                # 等待页面加载
                WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.TAG_NAME, "body"))
                )
                
                # 检查页面标题
                title = driver.title
                if title:
                    print(f"  ✅ 通过 | 标题: {title}")
                    passed += 1
                else:
                    print(f"  ❌ 失败 | 页面标题为空")
                    failed += 1
                    
            except Exception as e:
                print(f"  ❌ 失败 | 错误: {str(e)}")
                failed += 1
            
            print()
            time.sleep(1)
        
        # 打印测试结果
        print("=" * 70)
        print(f"📊 测试结果汇总")
        print("=" * 70)
        print(f"总页面数: {len(PAGES)}")
        print(f"✅ 通过: {passed}")
        print(f"❌ 失败: {failed}")
        print(f"通过率: {passed/len(PAGES)*100:.1f}%")
        print("=" * 70)
        
        if failed == 0:
            print("\n🎉 所有测试通过！网站运行正常！")
            return True
        else:
            print(f"\n⚠️  有 {failed} 个页面测试失败，请检查")
            return False
            
    except Exception as e:
        print(f"\n❌ 测试执行出错: {str(e)}")
        print("\n提示: 请确保 Flask 服务已启动 (python app.py)")
        return False
        
    finally:
        if driver:
            print("\n关闭浏览器...")
            driver.quit()
            print("✅ 浏览器已关闭")


if __name__ == "__main__":
    success = test_pages()
    sys.exit(0 if success else 1)
