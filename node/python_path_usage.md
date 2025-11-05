# 📘 Python `pathlib.Path` 用法总结

`Path` 是 Python 标准库 `pathlib` 中的核心类，用于处理文件与目录路径。相比传统的 `os.path`，它更直观、安全且可读性高。

---

## 🧩 一、导入方式

```python
from pathlib import Path
```

---

## 📁 二、创建路径对象

```python
p = Path("data.txt")  # 表示一个文件路径
d = Path("folder")    # 表示一个文件夹路径
```

`Path` 只是一个路径对象，不会立刻创建文件或文件夹。

---

## 🪶 三、常用属性

| 属性 | 说明 | 示例 |
|------|------|------|
| `p.name` | 文件名 | `"data.txt"` |
| `p.suffix` | 文件后缀（带点） | `".txt"` |
| `p.stem` | 文件名（无后缀） | `"data"` |
| `p.parent` | 父目录 | `Path('.')` |
| `p.exists()` | 路径是否存在 | `True` / `False` |
| `p.is_file()` | 是否是文件 | |
| `p.is_dir()` | 是否是目录 | |

---

## 🧱 四、常见操作

### 1️⃣ 路径拼接

```python
media_dir = Path("C:/Anki2/User1/collection.media")
file_path = media_dir / "hello.mp3"
# 输出: C:/Anki2/User1/collection.media/hello.mp3
```

`/` 运算符被重载，用来拼接路径。

---

### 2️⃣ 写入文件

#### 写入文本
```python
p = Path("hello.txt")
p.write_text("Hello, world!", encoding="utf-8")
```

#### 写入二进制（音频/图片）
```python
p.write_bytes(b"binary data")
```

---

### 3️⃣ 读取文件

```python
text = p.read_text(encoding="utf-8")
binary = p.read_bytes()
```

---

### 4️⃣ 创建目录

```python
d = Path("my_folder")
d.mkdir(parents=True, exist_ok=True)
```

- `parents=True` → 自动创建多级目录  
- `exist_ok=True` → 若已存在不会报错

---

### 5️⃣ 绝对路径

```python
print(p.resolve())
# 输出: C:\Users\Terry\hello.txt
```

---

## 🧠 五、与传统 os.path 对比

| 功能 | `os.path` 写法 | `pathlib.Path` 写法 |
|------|-----------------|----------------------|
| 拼接路径 | `os.path.join(a, b)` | `Path(a) / b` |
| 获取父目录 | `os.path.dirname(p)` | `Path(p).parent` |
| 获取文件名 | `os.path.basename(p)` | `Path(p).name` |
| 获取后缀 | `os.path.splitext(p)[1]` | `Path(p).suffix` |
| 判断存在 | `os.path.exists(p)` | `Path(p).exists()` |

---

## ✅ 六、在项目中的典型用途

在 `export_tsv_demo.py` 里：

```python
(media_dir / filename).write_bytes(audio)
```
代表：  
- 拼接路径（媒体目录 + 文件名）  
- 写入二进制音频文件  
- 若不存在则自动创建

---

## 📄 七、总结

| 场景 | 用法 |
|------|------|
| 创建路径对象 | `Path("file.txt")` |
| 拼接路径 | `p / "subdir"` |
| 写入文本 | `p.write_text("内容")` |
| 写入音频 | `p.write_bytes(b"data")` |
| 读取 | `p.read_text()` / `p.read_bytes()` |
| 获取绝对路径 | `p.resolve()` |
| 检查存在 | `p.exists()` |

---

🪶 `Path` 让文件操作更像“对象”，不再是字符串拼接，让代码更整洁、更安全。

