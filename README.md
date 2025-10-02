
# English 项目开发环境设置

本项目基于 Python，推荐使用虚拟环境来隔离依赖。以下步骤适用于 macOS / Linux / Windows。

---

## 1. 克隆项目
```bash
git clone <repo-url>
cd lang
```

---

## 2. 创建虚拟环境

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Windows (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

激活后，命令行前面会出现 `(.venv)`，表示你已经进入虚拟环境。

---

## 3. 安装依赖（开发模式）

在项目根目录（包含 `pyproject.toml` 的目录）执行：
```bash
pip install -e .
```

这里的 `.` 表示当前目录，`-e` 表示 **开发模式安装**：  
- 这样安装后，Python 会直接引用 `src/english` 里的源码。  
- 你修改源码后，无需重新安装，`import` 总是最新的。  

---

## 4. 检查是否安装成功
```bash
pip list
```

你应该能看到类似：
```
english   0.1.0
edge-tts  6.x.x
```

---

## 5. 验证导入
你现在可以直接在 Python 代码里写：
```python
from english.tts.stream import text_to_audio_stream
```

不需要额外的 `sys.path.append`。

---

## 6. 常见问题

### 为什么要用 `-e`？
因为这是 **开发模式安装**，方便调试和修改源码，无需每次重新 `pip install`。

### 和 `requirements.txt` 的关系？
如果项目已经有 `pyproject.toml`，就不需要 `requirements.txt`。  
依赖统一写在 `pyproject.toml` 的 `[project] dependencies` 里。

---

## 7. 下一步建议
- 在 `scripts/` 里放一些 demo 脚本，例如：
  ```bash
  python scripts/demo_tts.py
  ```
- demo 脚本里可以直接导入：
  ```python
  from english.tts.stream import text_to_audio_stream
  ```
