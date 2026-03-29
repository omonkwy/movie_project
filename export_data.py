#3.这个模块只负责将最终的 DataFrame 保存为 CSV，供 Tableau 使用
# export_data.py
import pandas as pd

def export_to_csv(df, output_path):
    """将 DataFrame 保存为 CSV 文件"""
    print(f"正在导出数据到: {output_path}")
    df.to_csv(output_path, index=False)
    print("导出完成")
