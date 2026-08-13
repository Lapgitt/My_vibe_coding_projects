# 斐波那契数列项目

一个用于学习斐波那契数列（Fibonacci sequence）的小项目：包含计算函数、示例主程序、运行结果、自然科普文档和可视化图表。

斐波那契数列定义为：`F(0) = 0`，`F(1) = 1`，`F(n) = F(n-1) + F(n-2)`（n ≥ 2），即 `0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, ...`。

## 目录结构（按文件类型整理）

```
python_code/
├── README.md                          # 项目说明（本文件）
├── python/                            # Python 源代码
│   ├── fibonacci.py                   # 计算斐波那契数列第 n 项的函数
│   ├── fibonacci_commented.py         # 带逐行中文注释的副本
│   └── main.py                        # 导入函数并打印前 15 个斐波那契数
├── html/                              # 网页文件
│   └── fibonacci_chart.html           # 柱状图可视化前 15 个斐波那契数
├── docs/                              # 文档
│   └── 斐波那契数列说明.md              # 斐波那契数列在自然界中的例子
└── txt/                               # 文本文件
    └── output.txt                     # main.py 的运行结果
```

## 运行方法

需要安装 Python 3（无需第三方依赖）。

### 1. 运行主程序（打印前 15 个斐波那契数）

```bash
cd python
python main.py
```

输出示例（前 15 项）：

```
F(0) = 0
F(1) = 1
F(2) = 1
...
F(13) = 233
F(14) = 377
```

### 2. 将运行结果保存到文件

```bash
cd python
python main.py > ../txt/output.txt
```

（PowerShell 下可改用：`python main.py | Out-File ../txt/output.txt -Encoding utf8`）

### 3. 运行带注释的版本（自带同样的测试输出）

```bash
cd python
python fibonacci_commented.py
```

### 4. 在代码中直接使用函数

```python
from fibonacci import fibonacci

print(fibonacci(10))   # 55（第 10 项）
print(fibonacci(0))    # 0（第 0 项，数列从第 0 项开始）
```

### 5. 查看可视化柱状图

直接用浏览器打开 `html/fibonacci_chart.html`，无需服务器。

## 相关文档

- 斐波那契数列在自然界中的例子（花瓣、向日葵螺旋、叶序、蜜蜂家谱等）：见 `docs/斐波那契数列说明.md`
