# 🚀 快速开始指南

## 30秒快速启动

### 方式一：图形界面（推荐）

```bash
# 1. 双击运行
start.bat

# 2. 点击 "▶ 启动服务"

# 3. 点击 "🌍打开浏览器"
```

### 方式二：命令行

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 启动服务
python app.py

# 3. 浏览器访问 http://127.0.0.1:5000
```

---

## 📋 页面速查表

| 功能 | URL | 用途 |
|------|-----|------|
| 🏠 首页 | `/` | 搜索、导航 |
| 🔐 登录 | `/login` | 表单提交练习 |
| 🖼️ Iframe | `/frames` | 表单切换练习 |
| 🔔 弹窗 | `/alerts` | Alert/Confirm/Prompt |
| 📋 下拉框 | `/dropdown` | Select 操作 |
| 🖱️ 鼠标键盘 | `/mouse-keyboard` | ActionChains/Keys |
| 🪟 多窗口 | `/windows` | 窗口句柄切换 |
| 🎯 元素定位 | `/elements` | 八大定位方法 |

---

## 🔑 测试账号

| 用户名 | 密码 |
|--------|------|
| admin | 123456 |
| test | test123 |
| student | student123 |

---

## 🎯 常用元素 ID

```python
# 首页
search-input      # 搜索框
search-btn        # 搜索按钮

# 登录页
username          # 用户名输入框
password          # 密码输入框
login-btn         # 登录按钮

# iframe
test-frame        # iframe 元素
frame-input       # iframe 内输入框
frame-btn         # iframe 内按钮

# 弹窗
alert-btn         # Alert 按钮
confirm-btn       # Confirm 按钮
prompt-btn        # Prompt 按钮

# 下拉框
single-select     # 单选下拉框
multi-select      # 多选下拉框

# 鼠标操作
hover-box         # 悬停区域
double-click-box  # 双击区域
right-click-box   # 右键区域
keyboard-input    # 键盘输入框

# 多窗口
link-product      # 产品链接
link-terms        # 条款链接
link-contact      # 联系链接

# 通用
back-home         # 返回首页链接
```

---

## 💡 常用代码片段

### 基础模板
```python
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("http://www.sun.com")  # 或 http://127.0.0.1:5000

# 你的测试代码...

driver.quit()
```

### 登录示例
```python
driver.get("http://www.sun.com/login")
driver.find_element(By.ID, "username").send_keys("admin")
driver.find_element(By.ID, "password").send_keys("123456")
driver.find_element(By.ID, "login-btn").click()
```

### iframe 切换
```python
driver.get("http://www.sun.com/frames")
driver.switch_to.frame("test-frame")
# 在 iframe 内操作...
driver.switch_to.default_content()
```

### 弹窗处理
```python
driver.find_element(By.ID, "alert-btn").click()
alert = driver.switch_to.alert
print(alert.text)
alert.accept()
```

---

## 🔧 Host 配置（可选）

**Windows**: `C:\Windows\System32\drivers\etc\hosts`

添加一行：
```
127.0.0.1 www.sun.com
```

然后就可以使用：
```python
driver.get("http://www.sun.com")
```

---

## 📚 更多帮助

- 📖 完整文档: `README.md`
- 💻 代码示例: `EXAMPLES.md`
- 🧪 自动测试: `python test_all_pages.py`
- 📊 项目总结: `PROJECT_SUMMARY.md`

---

## ❓ 常见问题

**Q: 端口被占用？**  
A: 修改 `app.py` 中的端口号（默认 5000）

**Q: 无法访问 www.sun.com？**  
A: 检查 Hosts 文件配置，或使用 127.0.0.1:5000

**Q: 如何停止服务？**  
A: 在启动器中点击"停止服务"，或命令行按 Ctrl+C

---

**祝学习愉快！**
