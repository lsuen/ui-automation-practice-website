# UI Automation Practice Website

A lightweight, local-only web application for practicing **UI automation testing**
(Selenium, Playwright, Appium, or any WebDriver-based tool). Built with **Flask**,
it simulates everyday web scenarios such as login forms, iframes, dialogs,
dropdowns, mouse/keyboard actions and multi-window switching, so you can train
element locators and interaction flows against a stable site that never expires
and never blocks your scripts.

**Keywords:** UI automation, automated testing, Selenium, Playwright, WebDriver,
element locator, XPath, CSS selector, iframe, alert, dropdown, ActionChains,
multi-window, end-to-end testing, local test website, Flask, test practice,
agent testing.

---

## Why a local test site

Public demo websites used for Selenium/Playwright practice tend to disappear,
change their DOM, or add anti-bot measures. This project turns your own machine
into a predictable, offline, always-available playground:

- **Stable**: the DOM never silently changes between versions.
- **Controlled**: you can edit templates to build your own scenarios.
- **Offline**: no network access required; works in classrooms or offline environments.
- **Zero anti-crawl**: no captchas, no rate limiting, no detection.

### UI automation is back, and AI agents are why

Years ago UI automation was de-prioritized because scripts broke easily and were
expensive to maintain. That era is over: in the AI era, coding agents and AI
testers drive browsers themselves through tools like Selenium and Playwright.
UI automation is back at the center of testing. This site gives you a stable
target to learn the fundamentals, keep your skills sharp, and let agents verify
their own browser workflows.

---

## Features

- 8 typical scenario pages covering the core knowledge points of UI automation
- Element locator practice panel on every page (IDs, names, XPath, CSS, etc.)
- Simulated login with session handling and test accounts
- Nested iframe switching
- JavaScript dialogs (alert / confirm / prompt)
- Single and multi select dropdowns
- Mouse actions (hover, double-click, right-click) and keyboard shortcuts
- Multi-window switching with three child windows
- Built-in web search mock (search-engine-style home page)
- GUI launcher (Tkinter) for one-click start/stop (Windows)
- Optional `www.sun.com` local domain via hosts file, for more realistic URLs

---

## Quick start

### Requirements

- Python 3.7+
- Google Chrome (or any Chromium-based browser)
- A WebDriver library of your choice: Selenium, Playwright, etc.

> Windows users who do not want to install Python or run commands: download
> `UITestWebsite-win64.zip` from the [Releases](https://github.com/lsuen/ui-automation-practice-website/releases)
> page, unzip it, and double-click `UITestWebsite.exe`.

### 1. Install dependencies

```bash
cd ui-automation-practice-website
pip install -r requirements.txt
```

The only runtime dependencies are Flask and webdriver-manager
(for automatic ChromeDriver management).

### 2. Start the server

CLI mode:

```bash
python app.py
```

GUI launcher mode (recommended on Windows):

```bash
python launcher.py
```

### 3. Open the site

- Local address: http://127.0.0.1:5000

That is it. No build step, no config file, no screenshot needed.

### Optional: use a real domain (www.sun.com)

Add one line to your hosts file to reach the site at `http://www.sun.com` and
write more realistic locators and URLs:

```
127.0.0.1 www.sun.com
```

- Windows: edit `C:\Windows\System32\drivers\etc\hosts` (as administrator).
- macOS / Linux: `sudo nano /etc/hosts`, then `ipconfig /flushdns`
  (Windows) or `sudo dscacheutil -flushcache` (macOS).

The GUI launcher can configure the hosts entry automatically.

---

## Scenario pages

| Page              | URL                | Skills to practice                                        |
| ----------------- | ------------------ | --------------------------------------------------------- |
| Home (mock search)| `/`                | Navigation, input, click, query params                   |
| Login             | `/login`           | Forms, submit, sessions, error handling                  |
| Iframe            | `/frames`          | `switch_to.frame()` and back to default content          |
| Dialogs           | `/alerts`          | alert / confirm / prompt, `accept()` / `dismiss()`       |
| Dropdowns         | `/dropdown`        | Single / multi select with the `Select` class            |
| Mouse & Keyboard  | `/mouse-keyboard`  | `ActionChains`, hover, double click, right click, `Keys` |
| Multi-window      | `/windows`         | `window_handles`, `switch_to.window()`                    |
| Element locators  | `/elements`        | ID / Name / Class / Tag / Link Text / Partial Link / XPath / CSS |

### Test accounts

| Username | Password    |
| -------- | ----------- |
| admin    | 123456      |
| test     | test123     |
| student  | student123  |

---

## Element locator reference

Every page shows a "locator hint" panel in the top-right corner listing the key
elements. Common IDs:

| Page            | Element         | Locator                      |
| --------------- | --------------- | ---------------------------- |
| Home            | search input    | `#search-input`              |
| Home            | search button   | `#search-btn`                |
| Login           | username field  | `#username`                  |
| Login           | password field  | `#password`                  |
| Login           | login button    | `#login-btn`                 |
| Iframe          | iframe element  | `#test-frame`                |
| Dialogs         | alert button    | `#alert-btn`                 |
| Dropdown        | single select   | `#single-select`             |
| Dropdown        | multi select    | `#multi-select`              |
| Mouse & Keyboard| hover box       | `#hover-box`                 |
| Mouse & Keyboard| double-click box| `#double-click-box`          |
| Multi-window    | product link    | `#link-product`              |
| Element locators| back to home    | `#back-home`                 |

A working Selenium example for the homepage:

```python
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("http://127.0.0.1:5000")

search_input = driver.find_element(By.ID, "search-input")
search_input.send_keys("selenium")

driver.find_element(By.ID, "search-btn").click()
driver.quit()
```

Full runnable examples for every scenario are in [EXAMPLES.md](EXAMPLES.md).
A one-page cheat sheet is in [QUICKSTART.md](QUICKSTART.md).

---

## Project structure

```
test_website/
├── app.py                  # Flask application (routes)
├── launcher.py             # Tkinter GUI launcher (optional)
├── download_chromedriver.py# Helper to fetch ChromeDriver manually
├── test_all_pages.py       # Smoke test that visits every page
├── requirements.txt        # Python dependencies
├── templates/              # HTML templates (one per scenario)
└── static/                 # CSS / JS / images
```

---

## Notes for AI agents and automation scripts

- The whole app runs locally with no external service dependencies, so it is
  safe to use as a target in CI or agent self-testing.
- Start it headless-compatible: any driver can point to the URLs above.
- For reproducible runs, use explicit waits instead of `time.sleep` where
  possible, mirroring real production practice.

---

## FAQ

**Port 5000 already in use?** Stop the occupying process or change the port in
`app.py`.

**Cannot reach `www.sun.com`?** Check the hosts file entry and flush the DNS
cache (`ipconfig /flushdns` on Windows).

**How to stop the server?** Click the stop button in the launcher, or press
Ctrl+C in the terminal.

**Can I create my own scenarios?** Yes. Add a route in `app.py` and an HTML
file in `templates/`. The site is intentionally simple to extend.

---

## Contributing

- Found a bug or a broken locator? Open an issue.
- Want a new scenario (file upload, drag-and-drop, paging, lazy load)?
  Pull requests are welcome.
- This project keeps things deliberately simple: a Flask app plus static HTML.
  Contributions that stay in that spirit are the most likely to be merged.

If this project helped you learn or get started with UI automation, please
give it a star. Stars are the clearest signal that a small open-source tool is
still useful to other people, and they help more testers discover it.

---

## About

A small side project born from a simple idea: testers need a dependable place
to practice UI automation, and public demo sites keep letting us down. It is
built with good old thinking plus vibecoding, with no budget, and it is
certainly not perfect — there may be a bug or two lurking. But it works, and it
serves its purpose: a place to learn, to review, and to let agents self-verify.

If you are a tester who enjoys technology and tinkering, hi. We are not alone:
UI automation had its ups and downs, and the AI era is bringing it back
center-stage. I hope this small site helps, and maybe we will cross paths
because of it.

License: [MIT](LICENSE)

---

# 中文说明

## 项目简介

一个轻量级的**本地 Web 测试网站**，用于练习 **UI 自动化测试**（Selenium、
Playwright、Appium 等任何 WebDriver 工具）。项目基于 **Flask** 实现，模拟了
登录表单、iframe 嵌套、JS 弹窗、下拉框、鼠标/键盘操作、多窗口切换等常见的
Web 场景，让你有一个永远不会过期、永远不会封脚本的稳定练习目标。

**关键词：** UI 自动化、自动化测试、Selenium、Playwright、WebDriver、元素
定位、XPath、CSS 选择器、iframe、弹窗、下拉框、鼠标操作、多窗口、端到端测试、
本地测试网站、Flask、实践练习、Agent 自测。

## 为什么需要本地测试网站

公网上的练习网站经常改版、下线或加反爬。本项目把整个练习环境放到你自己的
电脑上：

- **稳定**：页面结构不会在你学习期间悄悄变化。
- **可控**：改模板就能自造练习场景。
- **离线**：不依赖网络，教室或离线环境都能用。
- **零反爬**：没有验证码、没有频率限制。

### UI 自动化正在回归，而 AI Agent 正是原因

前几年 UI 自动化因为脚本易碎、维护成本高而被边缘化。现在已经不同：在 AI
时代，编码 Agent 和 AI 测试员会自己驱动浏览器完成操作（Selenium、Playwright
等都是常见手段），UI 自动化重新回到了测试的中心位置。这个网站为 Agent 提供
一个稳定目标，既能学习基础、保持手感，也能让 Agent 自测自己的浏览器流程。

## 快速开始

环境要求：Python 3.7+ 与 Chrome（或任意 Chromium 内核浏览器）。

```bash
pip install -r requirements.txt
python app.py                 # 命令行启动
# 或者（Windows 推荐）
python launcher.py            # 图形化启动器
```

浏览器访问 http://127.0.0.1:5000 即可。没有构建、没有配置文件、不用截图。

不想装 Python、不想敲命令？直接在 [Releases](https://github.com/lsuen/ui-automation-practice-website/releases) 页面下载 `UITestWebsite-win64.zip`，解压后双击 `UITestWebsite.exe` 就能用。

可选：在 hosts 文件中加入 `127.0.0.1 www.sun.com`，即可用
`http://www.sun.com` 访问，写出更接近真实项目的 URL 和定位方式。图形启动器
可自动配置该 hosts 项。

## 页面总览

| 页面 | 地址 | 练习点 |
| ---- | ---- | ------ |
| 首页（模拟搜索） | `/` | 导航、输入、点击、查询参数 |
| 登录页 | `/login` | 表单、提交、会话、错误提示 |
| iframe 演示 | `/frames` | `switch_to.frame()` 切换 |
| 弹窗演示 | `/alerts` | alert / confirm / prompt |
| 下拉框 | `/dropdown` | Select 单选与多选 |
| 鼠标键盘 | `/mouse-keyboard` | ActionChains、悬停、双击、右键、快捷键 |
| 多窗口 | `/windows` | `window_handles`、`switch_to.window()` |
| 元素定位 | `/elements` | 八大定位方法综合练习 |

测试账号：admin / 123456，test / test123，student / student123。

每个页面右上角有「元素定位提示」面板，列出关键元素及定位方式，常用 ID 对照
见上文英文部分的表格。

## 一点心里话

这是个小项目，源于一个朴素的想法：测试人需要一处可靠的地方练 UI 自动化，
而公网练习站总是让人失望。它靠想法加 vibe coding 搭出来，没有预算，代码
也不算精致，可能还藏着几个 bug——但它够用，达到了目的：一个能学、能复习、
能让 Agent 自测的地方。

如果你也是喜欢折腾技术、热爱折腾的测试工程师，你好。UI 自动化起起伏伏，
如今又在 AI 时代回到聚光灯下。希望这个小站能帮到你，也希望我们因为共同的
热爱而相遇。如果你觉得它有用，顺手点一个 Star，那是对这种小开源工具最实际
的鼓励。

开源协议：[MIT](LICENSE)