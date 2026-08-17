import tkinter as tk
from tkinter import messagebox, scrolledtext
import subprocess
import threading
import os
import sys
import webbrowser
import ctypes
import tempfile
import logging
import importlib.util


# ── Hosts 配置常量 ──────────────────────────────────────────────
HOSTS_PATH = r"C:\Windows\System32\drivers\etc\hosts"
HOST_ENTRY = "127.0.0.1 www.sun.com"
DOMAIN_URL = "http://www.sun.com:5000"
LOCAL_URL = "http://127.0.0.1:5000"

# 是否为 PyInstaller 冻结模式
IS_FROZEN = getattr(sys, 'frozen', False)


class FlaskLauncher:
    def __init__(self, root):
        self.root = root
        self.root.title("🚀 UI自动化测试网站 - 启动器")
        self.root.geometry("1024x768")
        self.root.resizable(False, False)
        
        # 设置样式
        self.setup_styles()
        
        # Flask 进程
        self.flask_process = None
        self.is_running = False

        # 域名访问：先尝试自动配置 Hosts
        self.access_url = LOCAL_URL
        self.host_configured = False
        self.configure_hosts()

        # 创建界面
        self.create_widgets()
        
    def setup_styles(self):
        """设置界面样式"""
        style = {
            'title_font': ('Microsoft YaHei', 16, 'bold'),
            'normal_font': ('Microsoft YaHei', 10),
            'button_font': ('Microsoft YaHei', 11, 'bold'),
            'log_font': ('Consolas', 9),
        }
        self.style = style
        
    def create_widgets(self):
        """创建界面组件"""
        # 标题
        title_frame = tk.Frame(self.root, bg='#667eea', height=80)
        title_frame.pack(fill='x')
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame, 
            text="🌐 UI自动化测试网站",
            font=self.style['title_font'],
            fg='white',
            bg='#667eea'
        )
        title_label.pack(pady=20)
        
        # 主内容区域
        content_frame = tk.Frame(self.root, padx=20, pady=20)
        content_frame.pack(fill='both', expand=True)
        
        # 状态显示
        status_frame = tk.LabelFrame(
            content_frame, 
            text="服务状态", 
            font=self.style['normal_font'],
            padx=15,
            pady=10
        )
        status_frame.pack(fill='x', pady=(0, 15))
        
        self.status_label = tk.Label(
            status_frame,
            text="⚪ 未启动",
            font=('Microsoft YaHei', 12, 'bold'),
            fg='#999'
        )
        self.status_label.pack(anchor='w')
        
        # 按钮区域
        button_frame = tk.Frame(content_frame)
        button_frame.pack(fill='x', pady=(0, 15))
        
        self.start_btn = tk.Button(
            button_frame,
            text="▶ 启动服务",
            font=self.style['button_font'],
            bg='#4caf50',
            fg='white',
            width=15,
            height=2,
            command=self.start_flask,
            cursor='hand2'
        )
        self.start_btn.pack(side='left', padx=5)
        
        self.stop_btn = tk.Button(
            button_frame,
            text="⏹ 停止服务",
            font=self.style['button_font'],
            bg='#f44336',
            fg='white',
            width=15,
            height=2,
            command=self.stop_flask,
            state='disabled',
            cursor='hand2'
        )
        self.stop_btn.pack(side='left', padx=5)
        
        browser_btn = tk.Button(
            button_frame,
            text="🌍 打开浏览器",
            font=self.style['button_font'],
            bg='#2196f3',
            fg='white',
            width=15,
            height=2,
            command=self.open_browser,
            cursor='hand2'
        )
        browser_btn.pack(side='left', padx=5)
        
        # Host 配置状态
        self.host_frame = tk.LabelFrame(
            content_frame,
            text="域名配置 (www.sun.com)",
            font=self.style['normal_font'],
            padx=15,
            pady=10
        )
        self.host_frame.pack(fill='x', pady=(0, 15))

        self.host_status_label = tk.Label(
            self.host_frame,
            text="",
            font=('Microsoft YaHei', 9),
            fg='#666',
            justify='left'
        )
        self.host_status_label.pack(anchor='w', side='left', fill='x', expand=True)

        self.host_retry_btn = tk.Button(
            self.host_frame,
            text="自动配置",
            font=('Microsoft YaHei', 9),
            command=self._try_admin_hosts,
            cursor='hand2'
        )
        self.host_retry_btn.pack(side='right')

        self._update_host_frame()
        
        # 日志区域
        log_frame = tk.LabelFrame(
            content_frame,
            text="运行日志",
            font=self.style['normal_font'],
            padx=10,
            pady=10
        )
        log_frame.pack(fill='both', expand=True)
        
        self.log_text = scrolledtext.ScrolledText(
            log_frame,
            height=12,
            font=self.style['log_font'],
            bg='#1e1e1e',
            fg='#d4d4d4',
            insertbackground='white',
            state='disabled'
        )
        self.log_text.pack(fill='both', expand=True)
        
        # 底部信息
        footer_frame = tk.Frame(content_frame)
        footer_frame.pack(fill='x', pady=(10, 0))
        
        tk.Label(
            footer_frame,
            text=f"💡 访问地址: {self.access_url}",
            font=('Microsoft YaHei', 9),
            fg='#667eea'
        ).pack(anchor='w')
        
        # 免责声明
        disclaimer_frame = tk.Frame(content_frame, bg='#f5f5f5', padx=10, pady=5)
        disclaimer_frame.pack(fill='x', pady=(5, 0))
        
        disclaimer_text = (
            "⚠️ 免责声明：本软件仅供教学与学习交流使用，作者 sunwenlong 对因使用本软件"
            "而产生的任何直接或间接损失不承担责任。使用者应自行承担使用本软件的一切风险，"
            "请勿将本软件用于任何违法违规用途。"
        )
        tk.Label(
            disclaimer_frame,
            text=disclaimer_text,
            font=('Microsoft YaHei', 8),
            fg='#999',
            bg='#f5f5f5',
            wraplength=620,
            justify='left'
        ).pack(anchor='w')
        
        tk.Label(
            disclaimer_frame,
            text="© 2024-2026 sunwenlong  All Rights Reserved.",
            font=('Microsoft YaHei', 8),
            fg='#aaa',
            bg='#f5f5f5'
        ).pack(anchor='e', pady=(2, 0))
        
    # ── Hosts 自动配置 ──────────────────────────────────────────

    def configure_hosts(self):
        """自动检测并配置 Hosts 文件，成功则使用域名访问"""
        try:
            if not os.path.exists(HOSTS_PATH):
                return
            with open(HOSTS_PATH, 'r', encoding='utf-8') as f:
                content = f.read()
            if HOST_ENTRY in content:
                self.host_configured = True
                self.access_url = DOMAIN_URL
                return
            # 直接写入（exe 以管理员运行时必然有权限）
            with open(HOSTS_PATH, 'a', encoding='utf-8') as f:
                f.write(f"\n# UI自动化测试网站\n{HOST_ENTRY}\n")
            self.host_configured = True
            self.access_url = DOMAIN_URL
            subprocess.run(
                ['ipconfig', '/flushdns'],
                capture_output=True, timeout=10
            )
        except PermissionError:
            # 开发模式权限不足，通过 PowerShell UAC 提权
            self._try_admin_hosts()
        except Exception:
            pass

    def _try_admin_hosts(self):
        """通过 PowerShell + UAC 提权写入 Hosts（仅开发模式回退路径）"""
        if self.host_configured:
            return

        ps_cmd = (
            f"Add-Content -Path '{HOSTS_PATH}' "
            f"-Value \"`n# UI自动化测试网站`n{HOST_ENTRY}\" "
            f"-Encoding UTF8; ipconfig /flushdns | Out-Null"
        )
        result = ctypes.windll.shell32.ShellExecuteW(
            None, "runas", "powershell",
            f"-NoProfile -Command \"{ps_cmd}\"",
            None, 0
        )
        if result > 32:
            self.root.after(3000, self._verify_hosts)

    def _verify_hosts(self):
        """验证 Hosts 是否配置成功，成功则切换为域名访问"""
        try:
            if not os.path.exists(HOSTS_PATH):
                return
            with open(HOSTS_PATH, 'r', encoding='utf-8') as f:
                if HOST_ENTRY in f.read():
                    self.host_configured = True
                    self.access_url = DOMAIN_URL
                    self._update_host_frame()
                    self._update_footer()
                    if self.is_running:
                        self.status_label.config(
                            text=f"🟢 运行中 - {self.access_url}",
                            fg='#4caf50'
                        )
                    self.log_message("✅ Hosts 配置成功，已切换为域名访问")
        except Exception:
            pass

    def _update_host_frame(self):
        """根据配置状态更新域名配置区域的 UI 显示"""
        if self.host_configured:
            self.host_status_label.config(
                text=f"✅ 已配置 — 访问地址: {self.access_url}",
                fg='#4caf50'
            )
            self.host_retry_btn.config(state='disabled', text="已配置")
        else:
            self.host_status_label.config(
                text=(
                    f"❌ 未配置 — 当前地址: {LOCAL_URL}\n"
                    f"   点击右侧按钮自动配置（需管理员权限）"
                ),
                fg='#f44336'
            )
            self.host_retry_btn.config(state='normal', text="自动配置")

    def _update_footer(self):
        """更新底部访问地址显示"""
        # 遍历底部信息区域，更新含"访问地址"的 Label
        for widget in self.root.winfo_children():
            self._update_footer_recursive(widget)

    def _update_footer_recursive(self, parent):
        for widget in parent.winfo_children():
            try:
                text = widget.cget('text')
                if '访问地址' in str(text):
                    widget.config(text=f"💡 访问地址: {self.access_url}")
            except Exception:
                pass
            if widget.winfo_children():
                self._update_footer_recursive(widget)

    # ── 日志与工具方法 ──────────────────────────────────────────

    def log_message(self, message):
        """添加日志消息"""
        self.log_text.config(state='normal')
        self.log_text.insert('end', message + '\n')
        self.log_text.see('end')
        self.log_text.config(state='disabled')
        
    def start_flask(self):
        """启动 Flask 服务"""
        if self.is_running:
            messagebox.showwarning("警告", "服务已在运行中！")
            return

        try:
            self.log_message("=" * 60)
            self.log_message("正在启动 Flask 服务...")

            if IS_FROZEN:
                self._start_flask_threaded()
            else:
                self._start_flask_subprocess()

        except Exception as e:
            self.log_message(f"❌ 启动失败: {str(e)}")
            messagebox.showerror("错误", f"启动失败:\n{str(e)}")

    def _start_flask_threaded(self):
        """冻结模式：在子线程中运行 Flask"""
        from werkzeug.serving import make_server

        # 动态加载 app 模块
        app_path = os.path.join(sys._MEIPASS, 'app.py')
        spec = importlib.util.spec_from_file_location("app_module", app_path)
        app_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(app_module)

        # 将 Werkzeug 日志重定向到 GUI
        werkzeug_logger = logging.getLogger('werkzeug')
        werkzeug_logger.setLevel(logging.INFO)
        gui_handler = logging.Handler()
        gui_handler.emit = (
            lambda record: self.root.after(
                0, lambda: self.log_message(record.getMessage())
            )
        )
        werkzeug_logger.addHandler(gui_handler)

        # 创建并启动服务器
        self._flask_server = make_server(
            '0.0.0.0', 5000, app_module.app, threaded=True
        )
        self._flask_thread = threading.Thread(
            target=self._flask_server.serve_forever, daemon=True
        )
        self._flask_thread.start()

        self._set_running_state()

    def _start_flask_subprocess(self):
        """开发模式：子进程启动"""
        current_dir = os.path.dirname(os.path.abspath(__file__))

        self.flask_process = subprocess.Popen(
            [sys.executable, 'app.py'],
            cwd=current_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            universal_newlines=True,
            bufsize=1
        )

        # 启动日志读取线程
        threading.Thread(target=self.read_logs, daemon=True).start()
        self._set_running_state()

    def _set_running_state(self):
        """统一设置「运行中」状态"""
        self.is_running = True
        self.start_btn.config(state='disabled')
        self.stop_btn.config(state='normal')
        self.status_label.config(
            text=f"🟢 运行中 - {self.access_url}", fg='#4caf50'
        )
        self.log_message("✅ Flask 服务已启动")
        self.log_message(f"📍 访问地址: {self.access_url}")
        self.log_message("=" * 60)
            
    def stop_flask(self):
        """停止 Flask 服务"""
        if not self.is_running:
            messagebox.showwarning("警告", "服务未在运行！")
            return

        try:
            self.log_message("\n正在停止 Flask 服务...")

            if IS_FROZEN:
                self._stop_flask_threaded()
            else:
                self._stop_flask_subprocess()

        except Exception as e:
            self.log_message(f"❌ 停止失败: {str(e)}")
            messagebox.showerror("错误", f"停止失败:\n{str(e)}")

    def _stop_flask_threaded(self):
        """停止线程模式的 Flask（通过 werkzeug shutdown）"""
        if hasattr(self, '_flask_server') and self._flask_server:
            threading.Thread(
                target=self._flask_server.shutdown, daemon=True
            ).start()

        self._set_stopped_state()

    def _stop_flask_subprocess(self):
        """停止子进程模式的 Flask"""
        if self.flask_process:
            self.flask_process.terminate()
            self.flask_process.wait(timeout=5)

        self._set_stopped_state()

    def _set_stopped_state(self):
        """统一设置「已停止」状态"""
        self.is_running = False
        self.start_btn.config(state='normal')
        self.stop_btn.config(state='disabled')
        self.status_label.config(text="⚪ 已停止", fg='#999')
        self.log_message("✅ Flask 服务已停止")
        self.log_message("=" * 60)
            
    def read_logs(self):
        """读取 Flask 日志"""
        try:
            for line in self.flask_process.stdout:
                if line.strip():
                    self.log_message(line.strip())
        except Exception as e:
            pass
            
    def open_browser(self):
        """打开浏览器"""
        url = self.access_url

        if not self.is_running:
            response = messagebox.askyesno(
                "提示",
                "服务尚未启动，是否先启动服务？"
            )
            if response:
                self.start_flask()
                self.root.after(2000, lambda: webbrowser.open(url))
            return

        webbrowser.open(url)
        self.log_message(f"\n🌍 已打开浏览器: {url}")


def main():
    root = tk.Tk()
    app = FlaskLauncher(root)
    
    # 窗口居中
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()


if __name__ == '__main__':
    main()
