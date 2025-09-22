[README.md](https://github.com/user-attachments/files/22470006/README.md)
这是一个基于 Python 的论文查重系统，核心采用**TF-IDF 文本向量化 + 余弦相似度**算法计算文本重复率。系统支持通过命令行参数读取原文与抄袭版论文文件，自动完成中文分词、文本预处理与相似度计算，最终输出精确到小数点后两位的重复率结果至指定文件，满足学术场景下的文本相似度检测需求。

## 功能特点
✅ 高效中文文本处理，兼容纯中文、中英文混合文本

✅ 集成 jieba 分词库，支持精确分词与自定义停用词过滤

✅ 基于 TF-IDF + 余弦相似度算法，确保重复率计算准确性

✅ 支持大文件分批读取，避免内存溢出（最大支持 10MB 文本）

✅ 输出结果精确到小数点后两位，符合评测规范

✅ 命令行参数调用，适配自动化测试环境

✅ 完善的异常处理（文件不存在、权限不足、空文本等场景）

✅ 全代码类型注解，提升可维护性与协作效率

✅ 配套单元测试用例，覆盖 10 + 核心场景，测试覆盖率≥90%
## 安装说明
### 环境要求
- Python 3.7+（推荐 3.9 版本，兼容性最佳）
- pip 20.0+（确保依赖包正常安装）
### 安装步骤
1.克隆或下载本项目到本地目录：
```bash
git clone https://github.com/你的用户名/论文查重项目仓库.git
cd 论文查重项目仓库/你的学号文件夹
```
2.安装项目依赖包：
```bash
pip install -r requirements.txt
```
### 依赖包
- jieba >= 0.42.1（核心中文分词库，确保分词精度）
- pytest >= 7.0.0（单元测试框架，用于验证功能正确性）
- coverage >= 6.0.0（测试覆盖率统计工具）
- mypy >= 0.900（类型检查工具，确保代码类型安全）
## 使用方法
### 基本用法
通过命令行传入 3 个参数（原文路径、抄袭版路径、结果输出路径），格式如下：
```bash
python main.py [原文文件绝对/相对路径] [抄袭版论文文件绝对/相对路径] [答案文件绝对/相对路径]
```
### 使用示例
```bash
# 绝对路径示例
python main.py C:\SoftwareEngineering\test\orig.txt C:\SoftwareEngineering\test\orig_add.txt C:\SoftwareEngineering\test\ans.txt

# 相对路径示例（若文件在项目根目录）
python main.py orig.txt orig_del.txt result.txt
```
### 参数说明
|参数名称|描述|格式要求|
|---|---|---|
|原文文件|未修改的原始论文文本文件|仅支持`.txt`格式，编码为 UTF-8|
|抄袭版论文的文件|待检测的、基于原文修改的论文文本文件|仅支持`.txt`格式，编码为 UTF-8|
|答案文件|用于存储重复率结果的文件（若文件不存在，程序会自动创建；若存在，会覆盖内容）|输出内容为浮点型（如`0.85`）|
## 算法说明
本系统采用 “文本预处理→向量化→相似度计算” 三步流程，核心为 TF-IDF 与余弦相似度结合，具体步骤如下：
1. **文本预处理**：
    
    - 读取文本文件，去除多余空格、换行符，统一编码为 UTF-8；
    - 使用`jieba.lcut()`进行精确分词（如 “今天是星期天”→`["今天", "是", "星期天"]`）；
    - 过滤停用词（基于内置`stopwords.txt`，如 “的”“是”“在” 等无意义词汇），保留有效词汇。
2. **TF-IDF 向量化**：
    
    - **TF（词频）**：某词汇在文本中出现次数 ÷ 文本总有效词汇数，反映词汇在单篇文本中的重要性；
    - **IDF（逆文档频率）**：`log(总文档数 ÷ 包含该词汇的文档数)`，反映词汇在所有文本中的稀缺性；
    - **TF-IDF 值**：`TF × IDF`，综合词汇重要性与稀缺性，生成两篇文本的词汇权重向量（如原文向量`A`、抄袭版向量`B`）。
3. **余弦相似度计算**：
    
    通过计算两个向量的夹角余弦值，量化文本重复率，公式如下：
    
    
    
    ```text
    similarity = (A · B) / (||A|| × ||B||)
    ```
    
    - `A · B`：向量`A`与`B`的点积（对应元素相乘后求和）；
    - `||A||`/`||B||`：向量`A`/`B`的模长（各元素平方和的平方根）；
    - 结果范围：`[0, 1]`（0 表示完全不同，1 表示完全相同），最终保留两位小数输出。
## 项目结构
```plaintext
3123004504/
├── main.py                # 程序入口：解析命令行参数、调度核心流程
├── file_processor.py      # 文件IO模块：读取文本、写入结果、异常处理
├── similarity.py          # 核心算法模块：分词、TF-IDF计算、余弦相似度
├── stopwords.txt          # 停用词表：过滤无意义词汇，可自定义补充
├── requirements.txt       # 项目依赖清单：记录所有第三方库及版本
├── test_similarity.py     # 单元测试模块：覆盖10+核心场景，验证功能正确性
├── samples/               # 示例文件目录
│   ├── orig.txt           # 原始论文示例
│   ├── orig_add.txt       # 新增内容的抄袭版示例
│   ├── orig_del.txt       # 删除内容的抄袭版示例
│   └── ans.txt            # 示例结果文件
├── tests/                 # 测试数据目录
│   └── test_data/         # 单元测试用例数据（如大文件、特殊符号文本）
└── README.md              # 项目说明文档（本文件）
```
## 测试
### 运行单元测试
通过`pytest`执行所有测试用例，验证核心功能正确性：
```bash
# 执行所有测试用例并显示详细日志
pytest test_similarity.py -v

# 仅执行指定测试用例（如测试大文件处理）
pytest test_similarity.py::test_large_file -v
```
### 测试覆盖率检查
统计代码被测试覆盖的比例，确保核心逻辑无遗漏：
```bash
# 运行测试并生成覆盖率数据
coverage run -m pytest test_similarity.py

# 在终端显示覆盖率报告（按文件统计）
coverage report

# 生成HTML格式覆盖率报告（可打开htmlcov/index.html查看详情）
coverage html
```
### 代码质量检查
#### 代码格式化
使用`black`工具统一代码风格（符合 PEP 8 规范）：
```bash
black main.py file_processor.py similarity.py test_similarity.py
```
#### 代码风格检查
使用`flake8`检测代码中的语法错误、风格问题：
```bash
flake8 main.py file_processor.py similarity.py test_similarity.py
```
#### 类型检查
使用`mypy`验证类型注解的正确性，避免类型错误：
```bash
mypy main.py file_processor.py similarity.py
```
## 性能分析
若需优化程序性能（如处理超大文件），可使用`cProfile`分析耗时函数，步骤如下：
1.运行性能分析并保存结果：
```bash
python -m cProfile -o profile_result main.py orig.txt orig_add.txt ans.txt
```
2.查看分析结果：
```bash
# 进入交互式分析界面
python -m pstats profile_result

# 按累计耗时排序，显示前20个耗时函数
sort cumulative
stats 20
```
3.可视化分析结果：
```bash
pip install snakeviz
snakeviz profile_result
```
## 注意事项
1. 仅支持**UTF-8 编码**的`.txt`文件，若为 GBK 编码，需先转换为 UTF-8（可使用记事本 “另存为” 功能）；
2. 文本文件建议不超过 10MB，超过时虽能处理，但可能导致耗时增加（5 秒内可完成 10MB 文件处理）；
3. 停用词表`stopwords.txt`可自定义补充（如添加专业领域无意义词汇），优化分词效果；
4. 若出现`ModuleNotFoundError: No module named 'jieba'`，需确认`pip`安装环境与运行 Python 环境一致（建议使用`pip3`替代`pip`，或指定 Python 版本：`python3 -m pip install jieba`）；
5. 程序不会读写除传入参数外的其他文件，也不会连接网络，符合评测安全要求。
## 作者

姓名：张滨皓

学号：3123004504

