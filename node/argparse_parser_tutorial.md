# argparse 与 parser 示例讲解

## 一、parser 是什么

在 `export_tsv_demo.py` 的 `main()` 函数中：

```python
parser = argparse.ArgumentParser(description="Export cards TSV and generate audio into Anki media folder")
parser.add_argument("-o", "--out", default="anki_notes.tsv", help="Output TSV path (default: anki_notes.tsv)")
parser.add_argument("--voice", default="en-GB-LibbyNeural", help="TTS voice name")
args = parser.parse_args()
```

### 🧩 parser 的含义

`parser` 是 `argparse.ArgumentParser` 的一个实例。  
它的作用是 **解析命令行参数**。  
让脚本可以通过命令行输入选项控制行为。

例如：

```bash
python export_tsv_demo.py -o output.tsv --voice en-US-GuyNeural
```

此时：

```python
args.out == "output.tsv"
args.voice == "en-US-GuyNeural"
```

---

## 二、argparse 是 Python 自带库

- 模块名：`argparse`
- Python 标准库（自带）
- 不需要安装，直接 `import argparse` 即可。

主要用于编写命令行工具（CLI），方便从命令行传入参数。

---

## 三、argparse 最小示例

```python
import argparse

parser = argparse.ArgumentParser(description="示例：解析命令行参数")
parser.add_argument("-n", "--name", help="你的名字")
parser.add_argument("-a", "--age", type=int, help="你的年龄", default=18)

args = parser.parse_args()

print(f"你好，{args.name}！你今年 {args.age} 岁。")
```

运行：

```bash
python demo.py -n Terry -a 25
```
输出：
```
你好，Terry！你今年 25 岁。
```

---

## 四、常见参数说明

| 方法 | 作用 | 示例 |
|------|------|------|
| `ArgumentParser(description="...")` | 创建解析器并设置帮助说明 | |
| `add_argument()` | 添加一个命令行参数 | `parser.add_argument("--name")` |
| `type=` | 指定参数类型 | `type=int` |
| `default=` | 默认值 | `default="guest"` |
| `help=` | 帮助文字 | |
| `action="store_true"` | 创建布尔开关参数 | |
| `parse_args()` | 执行解析 | |

---

## 五、帮助信息

命令行运行：

```bash
python demo.py -h
```

输出：

```
usage: demo.py [-h] [-n NAME] [-a AGE]
示例：解析命令行参数

options:
  -h, --help            show this help message and exit
  -n NAME, --name NAME  你的名字
  -a AGE, --age AGE     你的年龄
```

---

## 六、结合你的项目

在 `export_tsv_demo.py` 中：

```python
parser = argparse.ArgumentParser(description="Export cards TSV and generate audio")
parser.add_argument("-o", "--out", default="anki_notes.tsv")
parser.add_argument("--voice", default="en-GB-LibbyNeural")
args = parser.parse_args()
```

你可以运行：

```bash
python export_tsv_demo.py -o mycards.tsv --voice en-US-GuyNeural
```

来指定输出文件名和语音类型。

---

## ✅ 总结

> `argparse` 是 Python 自带的命令行参数解析库。  
> 它通过 `ArgumentParser` 实例（通常命名为 `parser`）来定义和解析命令行参数，
> 让 Python 脚本更灵活地接受用户输入。
