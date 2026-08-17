from flask import Flask, render_template, request, redirect, url_for, session
import os
import sys

# 获取资源根目录（兼容 PyInstaller 冻结模式）
BASE_DIR = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))

app = Flask(__name__,
            template_folder=os.path.join(BASE_DIR, 'templates'),
            static_folder=os.path.join(BASE_DIR, 'static'))
app.secret_key = 'test_website_secret_key_2024'

# 模拟用户数据库
USERS = {
    'admin': '123456',
    'test': 'test123',
    'student': 'student123'
}

# 模拟搜索结果
SEARCH_RESULTS = {
    'selenium': ['Selenium 官方文档', 'Selenium 教程', 'Selenium 实战'],
    'python': ['Python 官方网站', 'Python 教程', 'Python 编程'],
    '自动化': ['自动化测试入门', 'UI 自动化框架', '自动化实践']
}


@app.route('/')
def index():
    """首页 - 类似百度，支持搜索功能"""
    query = request.args.get('q', '')
    results = SEARCH_RESULTS.get(query, []) if query else []
    return render_template('index.html', query=query, results=results)


@app.route('/login')
def login_page():
    """登录页面 - 模拟 QQ 空间登录"""
    return render_template('login.html')


@app.route('/login/submit', methods=['POST'])
def login_submit():
    """处理登录请求"""
    username = request.form.get('username', '')
    password = request.form.get('password', '')
    
    if username in USERS and USERS[username] == password:
        session['logged_in'] = True
        session['username'] = username
        return redirect(url_for('user_center'))
    else:
        return render_template('login.html', error='用户名或密码错误')


@app.route('/user-center')
def user_center():
    """用户中心 - 登录后可见"""
    if not session.get('logged_in'):
        return redirect(url_for('login_page'))
    return render_template('user_center.html', username=session.get('username'))


@app.route('/frames')
def frames_demo():
    """iframe 嵌套演示页面"""
    return render_template('frames.html')


@app.route('/frame-content')
def frame_content():
    """iframe 内容页面"""
    return render_template('frame_content.html')


@app.route('/alerts')
def alerts_demo():
    """弹窗演示页面"""
    return render_template('alerts.html')


@app.route('/dropdown')
def dropdown_demo():
    """下拉框演示页面"""
    return render_template('dropdown.html')


@app.route('/mouse-keyboard')
def mouse_keyboard_demo():
    """鼠标键盘操作演示页面"""
    return render_template('mouse_keyboard.html')


@app.route('/windows')
def windows_demo():
    """多窗口切换演示页面"""
    return render_template('windows.html')


@app.route('/new-window')
def new_window():
    """新窗口页面"""
    page = request.args.get('page', 'default')
    
    pages = {
        'product': {
            'title': '产品介绍',
            'content': '这是我们公司的产品介绍页面。我们提供高质量的自动化测试解决方案，帮助开发团队提高测试效率。',
            'id': 'product-page'
        },
        'terms': {
            'title': '服务条款',
            'content': '本服务条款规定了使用本平台的基本规则。请仔细阅读并遵守相关规定，共同维护良好的测试环境。',
            'id': 'terms-page'
        },
        'contact': {
            'title': '联系我们',
            'content': '如果您有任何问题或建议，欢迎通过以下方式联系我们：\n邮箱：test@example.com\n电话：400-123-4567',
            'id': 'contact-page'
        }
    }
    
    page_info = pages.get(page, pages['product'])
    return render_template('new_window.html', 
                          page_title=page_info['title'],
                          page_content=page_info['content'],
                          page_id=page_info['id'])


@app.route('/elements')
def elements_demo():
    """八大元素定位综合练习页面"""
    return render_template('elements.html')


@app.route('/logout')
def logout():
    """退出登录"""
    session.clear()
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
