"""2.
查看数据的规模（行数、列数）。
理解每个字段的含义和数据类型。
发现数据中的明显问题（如缺失值、数据类型错误、JSON 嵌套字段等）。
记录关键信息，为后续的数据清洗和分析做准备"""
import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns

# 设置显示选项（在控制台中显示更多内容）
pd.set_option('display.max_columns', 100)
pd.set_option('display.max_rows', 200)

# 读取数据（使用绝对路径或相对路径）
# 假设数据文件在项目目录下
movies = pd.read_csv('D:/movie_project_pycharm/archive/movies_metadata.csv', low_memory=False)

# 1. 查看数据规模
print("数据集形状:", movies.shape)

# 2. 查看前5行
print("前5行数据:")
print(movies.head())

# 3. 查看字段信息
print("数据信息:")
print(movies.info())

# 4. 查看数值列的统计描述
print("数值列统计描述:")
print(movies.describe())

# 5. 检查缺失值
missing = movies.isnull().sum()
missing_percent = (missing / len(movies)) * 100
missing_table = pd.DataFrame({'缺失数量': missing, '缺失比例 (%)': missing_percent})
print("缺失情况（前10列）:")
print(missing_table.sort_values('缺失比例 (%)', ascending=False).head(10))

# 6. 查看关键JSON列的内容（例如genres）
print("genres列示例:")
print(movies['genres'].head())
