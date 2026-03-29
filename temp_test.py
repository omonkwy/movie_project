#临时测试脚本
import pandas as pd

df = pd.read_csv(r'D:\movie_project_pycharm\movies_final_for_tableau.csv')
print("最终形状:", df.shape)
print("列名:", df.columns.tolist())
print("前3行:\n", df.head(3))
print("缺失值统计:\n", df.isnull().sum().sort_values(ascending=False).head(10))