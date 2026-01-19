# PDF OCR Toolkit (Windows)

![Windows](https://img.shields.io/badge/OS-Windows-blue)
![Python](https://img.shields.io/badge/Python-3.8%2B-brightgreen)
![License](https://img.shields.io/badge/License-MIT-green)

> 将 **扫描 / 图片型 PDF** 转换为 **可搜索、可复制的文字 PDF**  
> 基于 **OCRmyPDF + Tesseract OCR + Ghostscript**  
> 适用系统：**Windows 10 / 11**

---

## 📑 目录
- [项目简介](#项目简介)
- [功能特性](#功能特性)
- [项目结构](#项目结构)
- [安装篇](#安装篇)
- [使用篇](#使用篇)
- [排错篇](#排错篇)
- [English Version](#english-version)
- [License](#license)

---

## 项目简介

本项目提供一套**稳定、可复用、适合开源发布**的 Windows OCR 解决方案，用于将：

- 图片型 / 扫描版 PDF  
转换为：
- 可搜索（Ctrl + F）
- 可复制粘贴
- 版式基本不变的文字 PDF

---

## 功能特性

- ✅ 中文（简体）OCR（可扩展中英）
- ✅ 批量处理整个文件夹
- ✅ 自动纠偏 / 自动旋转
- ✅ 生成标准 PDF（不破坏原版面）
- ✅ 提供一键运行脚本（.bat / .ps1）

---

## ⚡ 快速开始（推荐工作流）

1. 在项目根目录创建一个文件夹：`input_pdfs/`
2. 把你要处理的 PDF（扫描版/图片 PDF）都放进 `input_pdfs/`
3. 运行一键脚本：`run_ocr.bat` 或 `run_ocr.ps1`
4. 结果会输出到：`input_pdfs/ocr_out/`

> 如果你想用其它目录，也可以把路径写成：  
> `XX（例如：E:\123）`

---

## 项目结构

```text
pdf-ocr-toolkit/
├─ README.md              # 中文说明（本文件）
├─ README_EN.md           # English version
├─ requirements.txt       # Python 依赖
├─ ocr_pdf_folder.py      # 主 OCR 脚本
├─ run_ocr.bat            # 一键运行（CMD）
└─ run_ocr.ps1            # 一键运行（PowerShell）
```

---

## 安装篇

### 1️⃣ 安装 Python
- 已安装可跳过
- 确认：
```powershell
python --version
```

### 2️⃣ 安装 Tesseract OCR
- 安装 Windows 版（UB Mannheim）
- 勾选：
  - Chinese (Simplified) `chi_sim`
- 安装路径：  
  **XX（例如：C:\Program Files\Tesseract-OCR\）**

验证：
```powershell
tesseract --version
tesseract --list-langs
```

### 3️⃣ 安装 Ghostscript
推荐使用 Chocolatey：

```powershell
choco install ghostscript -y
```

验证：
```powershell
gswin64c --version
```

### 4️⃣ 安装 Python 依赖

```powershell
pip install -r requirements.txt
```

---

## 使用篇

### 方法一：命令行运行（推荐）

```powershell
python ocr_pdf_folder.py --input input_pdfs --lang chi_sim --optimize 0
```
示例：
```powershell
python ocr_pdf_folder.py --input E:\123 --lang chi_sim --optimize 0
```

### 方法二：一键运行（更省事）

#### CMD
双击：
```
run_ocr.bat
```

#### PowerShell
右键 → 使用 PowerShell 运行：
```
run_ocr.ps1
```

OCR 后文件输出至：
```
XX\ocr_out
```

---

## 排错篇

### ❓ 找不到 tesseract
- 检查是否安装
- 检查是否加入 PATH

### ❓ 找不到 gs / gswin64c
- 确认 Ghostscript 已安装
- 确认 bin 目录在 PATH

### ❓ pngquant 报错
- 使用参数：
```powershell
--optimize 0
```

---


## 🖼️ 使用前后对比（示意）

> 请将你自己的截图放入 `screenshots/` 目录，然后替换下方占位图。

**OCR 前（图片 PDF）**  
![Before OCR](screenshots/before.png)

**OCR 后（可搜索 PDF）**  
![After OCR](screenshots/after.png)

---

## English Version

Please see: [README_EN.md](README_EN.md)

---

## License

MIT License