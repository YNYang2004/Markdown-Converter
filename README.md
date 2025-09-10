# Markitdown 图形转换工具 (Markitdown GUI Converter)

这是一个基于微软的开源项目 [microsoft/markitdown](https://github.com/microsoft/markitdown) 制作的图形用户界面 (GUI) 工具。

本工具提供了一个简单直观的操作窗口，让不熟悉命令行的用户也能轻松地将各种类型的文件（如 PDF, Word, HTML等）转换为 Markdown 格式。

## ✨ 功能特性

- **简洁的图形界面**: 使用 `Tkinter` 构建，无需复杂的环境配置。
- **方便的文件选择**: 通过对话框轻松选择输入文件和输出路径。
- **自动命名**: 自动根据输入文件名建议输出文件名（例如 `test.pdf` -> `test.md`）。
- **异步处理**: 转换过程在后台线程中运行，防止大量文件转换时界面卡死。
- **实时日志**: 在界面上实时显示转换状态、成功信息或错误详情。
- **一键启动**: 提供 `.bat` 脚本，可自动激活 Conda 环境并启动程序。

## ⚙️ 运行环境要求

在使用本工具前，请确保你的电脑已满足以下条件：

1.  **安装 Anaconda 或 Miniconda**: 本工具依赖 Conda 来管理 Python 环境。
2.  **安装 `markitdown`**: 你需要创建一个专门的 Conda 环境，并在其中安装 `markitdown`。
    ```bash
    # 1. 创建一个名为 markitdown 的新环境 (推荐使用 Python 3.9+)
    conda create -n markitdown python=3.9

    # 2. 激活该环境
    conda activate markitdown

    # 3. 在此环境中安装 markitdown 库
    pip install markitdown
    ```

## 🚀 如何使用

1.  **下载项目**: 下载或克隆本仓库的所有文件 (`MarkDown_Converter.py` 和 `MarkDown_Converter.bat`) 到你电脑的任意文件夹中。
2.  **确认环境**: 确保你已经完成了上述“运行环境要求”中的所有步骤。
3.  **启动程序**: **直接双击 `MarkDown_Converter.bat` 文件**。它会自动激活正确的 Conda 环境并启动图形界面。
4.  **开始转换**:
    - 在程序窗口中，点击“浏览...”选择你要转换的文件。
    - 程序会自动为你生成一个输出路径，你也可以点击“另存为...”来自定义。
    - 点击“开始转换”按钮，并在下方的日志区查看转换进度和结果。

## 📄 文件说明

- **`MarkDown_Converter.py`**: 实现图形界面的核心 Python 脚本。
- **`MarkDown_Converter.bat`**: Windows 批处理脚本，用于一键激活 Conda 环境并启动 Python 程序。
- **`.vscode/`**: Visual Studio Code 编辑器的配置文件（可忽略）。