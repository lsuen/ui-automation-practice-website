# 📖 使用示例 - UI自动化测试网站

本文档提供了常见的 Selenium 自动化测试示例代码，帮助你快速上手。

## 🚀 前置准备

1. 启动测试网站（运行 `start.bat` 或 `python launcher.py`）
2. 确保可以访问 http://127.0.0.1:5000
3. 安装依赖：
   ```bash
   pip install selenium webdriver-manager
   ```

> **💡 提示**: 所有示例均基于 **Selenium 4.x** 和 **Chrome 浏览器**编写。

---

## 示例 1: 基础操作 - 打开页面和搜索

```python
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

# 创建浏览器驱动（推荐使用 webdriver-manager）
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# 打开首页
driver.get("http://www.sun.com")
# 或者使用: driver.get("http://127.0.0.1:5000")

# 等待页面加载
time.sleep(2)

# 定位搜索框并输入内容
search_input = driver.find_element(By.ID, "search-input")
search_input.send_keys("selenium")

# 点击搜索按钮
search_btn = driver.find_element(By.ID, "search-btn")
search_btn.click()

# 等待搜索结果
time.sleep(2)

# 关闭浏览器
driver.quit()
```

---

## 示例 2: 登录功能测试

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("http://www.sun.com/login")

# 输入用户名
username_input = driver.find_element(By.ID, "username")
username_input.clear()
username_input.send_keys("admin")

# 输入密码
password_input = driver.find_element(By.ID, "password")
password_input.clear()
password_input.send_keys("123456")

# 点击登录按钮
login_btn = driver.find_element(By.ID, "login-btn")
login_btn.click()

# 等待跳转
time.sleep(2)

# 验证是否登录成功（检查页面标题或URL）
print(f"当前页面标题: {driver.title}")
print(f"当前页面URL: {driver.current_url}")

driver.quit()
```

---

## 示例 3: iframe 切换操作

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("http://www.sun.com/frames")

time.sleep(2)

# 切换到 iframe
iframe = driver.find_element(By.ID, "test-frame")
driver.switch_to.frame(iframe)

# 在 iframe 内操作元素
frame_input = driver.find_element(By.ID, "frame-input")
frame_input.send_keys("这是在iframe内输入的内容")

frame_btn = driver.find_element(By.ID, "frame-btn")
frame_btn.click()

time.sleep(2)

# 切回主文档
driver.switch_to.default_content()

driver.quit()
```

---

## 示例 4: 弹窗处理

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("http://www.sun.com/alerts")

time.sleep(2)

# 处理 Alert 警告框
alert_btn = driver.find_element(By.ID, "alert-btn")
alert_btn.click()

# 切换到 alert 并接受
alert = driver.switch_to.alert
print(f"Alert 文本: {alert.text}")
alert.accept()

time.sleep(1)

# 处理 Confirm 确认框
confirm_btn = driver.find_element(By.ID, "confirm-btn")
confirm_btn.click()

confirm = driver.switch_to.alert
print(f"Confirm 文本: {confirm.text}")
confirm.accept()  # 点击确定
# confirm.dismiss()  # 点击取消

time.sleep(1)

# 处理 Prompt 提示框
prompt_btn = driver.find_element(By.ID, "prompt-btn")
prompt_btn.click()

prompt = driver.switch_to.alert
prompt.send_keys("这是输入的文本")
prompt.accept()

time.sleep(2)
driver.quit()
```

---

## 示例 5: 下拉框选择

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()
driver.get("http://www.sun.com/dropdown")

time.sleep(2)

# 单选下拉框
single_select = Select(driver.find_element(By.ID, "single-select"))

# 方式1: 通过可见文本选择
single_select.select_by_visible_text("苹果")

# 方式2: 通过值选择
# single_select.select_by_value("banana")

# 方式3: 通过索引选择
# single_select.select_by_index(2)

time.sleep(2)

# 多选下拉框
multi_select = Select(driver.find_element(By.ID, "multi-select"))
multi_select.select_by_visible_text("红色")
multi_select.select_by_visible_text("蓝色")
multi_select.select_by_visible_text("绿色")

time.sleep(2)

# 取消选择
# multi_select.deselect_all()

driver.quit()
```

---

## 示例 6: 鼠标操作（悬停、双击、右键）

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time

driver = webdriver.Chrome()
driver.get("http://www.sun.com/mouse-keyboard")

time.sleep(2)

# 鼠标悬停
hover_box = driver.find_element(By.ID, "hover-box")
ActionChains(driver).move_to_element(hover_box).perform()
print("执行了鼠标悬停")

time.sleep(2)

# 双击操作
double_click_box = driver.find_element(By.ID, "double-click-box")
ActionChains(driver).double_click(double_click_box).perform()
print("执行了双击")

time.sleep(2)

# 右键点击
right_click_box = driver.find_element(By.ID, "right-click-box")
ActionChains(driver).context_click(right_click_box).perform()
print("执行了右键点击")

time.sleep(2)
driver.quit()
```

---

## 示例 7: 键盘操作

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.get("http://www.sun.com/mouse-keyboard")

time.sleep(2)

# 定位输入框
input_box = driver.find_element(By.ID, "keyboard-input")

# 输入文本
input_box.send_keys("Hello Selenium")

time.sleep(1)

# Ctrl+A 全选
input_box.send_keys(Keys.CONTROL, "a")

time.sleep(1)

# Ctrl+C 复制
input_box.send_keys(Keys.CONTROL, "c")

time.sleep(1)

# Ctrl+V 粘贴
input_box.send_keys(Keys.CONTROL, "v")

time.sleep(1)

# Enter 键
input_box.send_keys(Keys.ENTER)

time.sleep(2)
driver.quit()
```

---

## 示例 8: 多窗口切换

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("http://www.sun.com/windows")

time.sleep(2)

# 获取当前窗口句柄
main_window = driver.current_window_handle
print(f"主窗口句柄: {main_window}")

# 点击链接打开新窗口
product_link = driver.find_element(By.ID, "link-product")
product_link.click()

time.sleep(2)

# 获取所有窗口句柄
all_windows = driver.window_handles
print(f"所有窗口: {all_windows}")

# 切换到新窗口
for window in all_windows:
    if window != main_window:
        driver.switch_to.window(window)
        print(f"切换到窗口: {driver.title}")
        break

time.sleep(2)

# 切回主窗口
driver.switch_to.window(main_window)
print(f"回到主窗口: {driver.title}")

time.sleep(2)
driver.quit()
```

---

## 示例 9: 八大元素定位方法综合练习

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("http://www.sun.com/elements")

time.sleep(2)

# 1. ID 定位
username = driver.find_element(By.ID, "username")
username.send_keys("test_user")

# 2. Name 定位
email = driver.find_element(By.NAME, "email")
email.send_keys("test@example.com")

# 3. Class 定位
password = driver.find_element(By.CLASS_NAME, "password-field")
password.send_keys("123456")

# 4. Tag 定位（注意：可能有多个 input 标签）
inputs = driver.find_elements(By.TAG_NAME, "input")
print(f"找到 {len(inputs)} 个 input 标签")

# 5. Link Text 定位
home_link = driver.find_element(By.LINK_TEXT, "首页")
print(f"链接文本: {home_link.text}")

# 6. Partial Link Text 定位
about_link = driver.find_element(By.PARTIAL_LINK_TEXT, "关于")
print(f"部分链接文本: {about_link.text}")

# 7. XPath 定位
xpath_input = driver.find_element(By.XPATH, "//input[@id='xpath-input']")
xpath_input.send_keys("XPath 定位测试")

# 8. CSS Selector 定位
css_input = driver.find_element(By.CSS_SELECTOR, "#xpath-input")
css_input.clear()
css_input.send_keys("CSS 定位测试")

time.sleep(2)
driver.quit()
```

---

## 示例 10: 显式等待和隐式等待

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

# 设置隐式等待（全局）
driver.implicitly_wait(10)

driver.get("http://www.sun.com")

# 显式等待 - 等待元素可见
try:
    search_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "search-input"))
    )
    search_input.send_keys("显式等待测试")
    print("✅ 元素已找到")
except Exception as e:
    print(f"❌ 等待超时: {e}")

# 等待元素可点击
try:
    search_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "search-btn"))
    )
    search_btn.click()
    print("✅ 按钮可点击")
except Exception as e:
    print(f"❌ 等待超时: {e}")

time.sleep(2)
driver.quit()
```

---

## 💡 最佳实践建议

### 1. 优先使用 ID 定位
```python
# ✅ 推荐
driver.find_element(By.ID, "username")

# ❌ 不推荐（不稳定）
driver.find_element(By.XPATH, "/html/body/div[1]/form/input[1]")
```

### 2. 合理使用等待
```python
# ✅ 推荐：显式等待
element = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "myElement"))
)

# ⚠️ 谨慎使用：固定等待
time.sleep(5)  # 只在调试时使用
```

### 3. 异常处理
```python
from selenium.common.exceptions import NoSuchElementException, TimeoutException

try:
    element = driver.find_element(By.ID, "nonexistent")
except NoSuchElementException:
    print("元素不存在")
except TimeoutException:
    print("等待超时")
```

### 4. 资源清理
```python
# 使用 try-finally 确保浏览器被关闭
try:
    driver = webdriver.Chrome()
    # 你的测试代码
finally:
    driver.quit()  # 始终关闭浏览器
```

---

## 🔗 更多资源

- [Selenium 官方文档](https://www.selenium.dev/documentation/)
- [Python Selenium API](https://selenium-python.readthedocs.io/)
- [Playwright 官方文档](https://playwright.dev/python/docs/intro)

---

祝学习愉快！
