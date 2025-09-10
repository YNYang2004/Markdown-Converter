import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import subprocess
import threading
import os

# --- Core Functions ---

def select_input_file():
    """Opens a dialog to select an input file and updates the GUI."""
    filepath = filedialog.askopenfilename(
        title="选择要转换的文件",
        filetypes=(("All files", "*.*"),)
    )
    if filepath:
        input_path_var.set(filepath)
        # 自动建议输出文件名
        base, _ = os.path.splitext(filepath)
        output_path_var.set(base + ".md")

def select_output_file():
    """Opens a dialog to select an output file path and updates the GUI."""
    filepath = filedialog.asksaveasfilename(
        title="选择 Markdown 输出路径",
        defaultextension=".md",
        filetypes=(("Markdown files", "*.md"), ("All files", "*.*"))
    )
    if filepath:
        output_path_var.set(filepath)

def run_conversion():
    """Runs the markitdown command in a separate thread to avoid freezing the GUI."""
    input_file = input_path_var.get()
    output_file = output_path_var.get()

    if not input_file or not output_file:
        messagebox.showerror("错误", "请输入输入和输出文件路径！")
        return

    # 禁用按钮，防止重复点击
    convert_button.config(state=tk.DISABLED)
    log_text.delete(1.0, tk.END)
    log_text.insert(tk.END, f"正在转换: {os.path.basename(input_file)}...\n\n")

    # 在一个新线程中运行命令，以防界面卡死
    thread = threading.Thread(target=execute_markitdown, args=(input_file, output_file))
    thread.start()

def execute_markitdown(input_path, output_path):
    """The actual subprocess call to markitdown."""
    try:
        # 构造命令
        command = ['markitdown', input_path, '-o', output_path]

        # 运行命令
        # CREATE_NO_WINDOW flag is for Windows to prevent a new console window from flashing.
        startupinfo = None
        if os.name == 'nt':
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True,
            encoding='utf-8',
            startupinfo=startupinfo
        )

        # 成功
        log_text.insert(tk.END, "✅ 转换成功！\n")
        log_text.insert(tk.END, f"文件已保存到: {output_path}\n")
        if result.stdout:
            log_text.insert(tk.END, "\n--- 输出信息 ---\n")
            log_text.insert(tk.END, result.stdout)

    except FileNotFoundError:
        # 如果找不到 'markitdown' 命令
        log_text.insert(tk.END, "❌ 错误：找不到 'markitdown' 命令。\n")
        log_text.insert(tk.END, "请确保您已在此环境下正确安装 markitdown，并且环境已激活。\n")
    except subprocess.CalledProcessError as e:
        # 如果命令执行失败
        log_text.insert(tk.END, f"❌ 转换失败！返回码: {e.returncode}\n")
        if e.stderr:
            log_text.insert(tk.END, "\n--- 错误信息 ---\n")
            log_text.insert(tk.END, e.stderr)
    except Exception as e:
        # 其他未知错误
        log_text.insert(tk.END, f"❌ 发生未知错误: {e}\n")
    finally:
        # 重新启用按钮
        convert_button.config(state=tk.NORMAL)


# --- GUI Setup ---
# 创建主窗口
root = tk.Tk()
root.title("Markitdown 图形转换工具")
root.geometry("700x500")

# 用于存储路径的变量
input_path_var = tk.StringVar()
output_path_var = tk.StringVar()

# 创建主框架
main_frame = tk.Frame(root, padx=10, pady=10)
main_frame.pack(fill=tk.BOTH, expand=True)

# --- 输入文件部分 ---
input_frame = tk.Frame(main_frame)
input_frame.pack(fill=tk.X, pady=5)

input_label = tk.Label(input_frame, text="输入文件:", width=10, anchor="w")
input_label.pack(side=tk.LEFT)

input_entry = tk.Entry(input_frame, textvariable=input_path_var)
input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

input_button = tk.Button(input_frame, text="浏览...", command=select_input_file)
input_button.pack(side=tk.LEFT)

# --- 输出文件部分 ---
output_frame = tk.Frame(main_frame)
output_frame.pack(fill=tk.X, pady=5)

output_label = tk.Label(output_frame, text="输出文件:", width=10, anchor="w")
output_label.pack(side=tk.LEFT)

output_entry = tk.Entry(output_frame, textvariable=output_path_var)
output_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

output_button = tk.Button(output_frame, text="另存为...", command=select_output_file)
output_button.pack(side=tk.LEFT)

# --- 转换按钮 ---
convert_button = tk.Button(main_frame, text="开始转换", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", command=run_conversion)
convert_button.pack(pady=15, fill=tk.X)

# --- 日志和输出信息框 ---
log_label = tk.Label(main_frame, text="状态和日志:", anchor="w")
log_label.pack(fill=tk.X)

log_text = scrolledtext.ScrolledText(main_frame, height=15, wrap=tk.WORD, font=("Courier New", 9))
log_text.pack(fill=tk.BOTH, expand=True, pady=5)

# 运行主循环
root.mainloop()