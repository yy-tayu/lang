# 🐍 Hello World Python

在使用 **VS Code** 开发 Python 时，需要代码提示和自动补全功能。以下是相关记录与示例。

---

## 💡 代码提示配置

1. **安装插件**
   - 安装 **Python 插件**（Microsoft 出品的 Python 扩展）。
   - 安装 **Pylance 插件**（微软推荐的语言服务器，智能提示和补全最强）。

2. **选择正确的 Python 解释器**
   - 使用快捷键 `Ctrl + Shift + P`
   - 输入并选择 **Python: Select Interpreter**

3. **常用快捷键**
   - `Ctrl + Space` → 手动触发补全  
   - `Ctrl + Shift + O` → 查看当前文件符号（函数/类列表）  
   - `F12` → 跳转到定义（查看源代码）  
   - `Alt + F12` → 在悬浮窗口中预览定义  

---

## 🧱 文件间调用示例

因为不是初学编程，我们直接演示如何让一个文件调用另一个文件的函数。

---

### 1️⃣ 定义函数：`utils.py`

```python
# utils.py
def greet(name):
    return f"Hello, {name}!"
```

---

### 2️⃣ 调用函数：`main.py`

```python
# main.py
import utils   # 引入整个模块

print(utils.greet("Alice"))  # 调用 utils.py 里的方法
```

---

## 🔧 其他导入方式

### 引入某个函数

```python
from utils import greet

print(greet("Bob"))
```

### 给导入的函数起别名

```python
from utils import greet as hello

print(hello("Charlie"))
```

---

✅ 这样即可在 VS Code 中实现：
- 文件间模块调用  
- 智能提示与自动补全  
- 快捷跳转与代码预览
