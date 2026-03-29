#1.数据清洗
"""
转换 budget 和 revenue 为数值类型。

处理 release_date 为 datetime 并提取年份、月份。

解析 JSON 列（genres、production_companies 等）。

处理缺失值（如 runtime 填充）
"""
# data_cleaning.py
import pandas as pd
import numpy as np
import ast
import os


def load_data(filepath):
    """加载原始数据"""
    print(f"正在加载数据: {filepath}")
    movies = pd.read_csv(filepath, low_memory=False)
    print(f"数据加载完成，形状: {movies.shape}")
    return movies


def convert_currency_columns(df, cols):
    """将预算和收入列转换为数值类型（去除逗号等）"""
    for col in cols:
        print(f"转换列: {col}")
        # 先转为字符串，移除逗号和美元符号，再转为数值
        df[col] = df[col].astype(str).str.replace(',', '').str.replace('$', '')
        # 转换为数值，无法转换的设为 NaN
        df[col] = pd.to_numeric(df[col], errors='coerce')
        print(f"  {col} 转换后数据类型: {df[col].dtype}")
        print(f"  非空数量: {df[col].notna().sum()}")
        print(f"  0值数量: {(df[col] == 0).sum()}")
    return df


def process_release_date(df):
    """处理上映日期，提取年份、月份等"""
    print("处理 release_date 列...")
    df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
    df['release_year'] = df['release_date'].dt.year
    df['release_month'] = df['release_date'].dt.month
    df['release_day'] = df['release_date'].dt.day
    print(f"  有效日期数量: {df['release_date'].notna().sum()}")
    print(f"  年份范围: {df['release_year'].min()} - {df['release_year'].max()}")
    return df


def parse_json_column(df, col_name):
    """解析 JSON 数组列，提取第一个元素的 name（假设每个列表都是对象数组）"""
    print(f"解析 JSON 列: {col_name}")

    # 定义解析函数
    def extract_names(json_str):
        if pd.isna(json_str):
            return []
        try:
            # 使用 ast.literal_eval 安全解析
            items = ast.literal_eval(json_str)
            # 如果是列表且每个元素是字典，提取 name
            if isinstance(items, list):
                return [item.get('name', '') for item in items if isinstance(item, dict)]
            else:
                return []
        except (ValueError, SyntaxError):
            return []

    # 生成新的列名，例如 genres -> genres_names
    new_col = col_name + '_names'
    df[new_col] = df[col_name].apply(extract_names)
    # 可选：提取第一个类型作为主类型
    df[col_name + '_primary'] = df[new_col].apply(lambda x: x[0] if x else None)
    print(f"  已创建列: {new_col} 和 {col_name}_primary")
    print(f"  示例: {df[col_name + '_primary'].dropna().head(3).tolist()}")
    return df


def fill_runtime_missing(df):
    """用中位数填充 runtime 缺失值"""
    print("处理 runtime 缺失值...")
    median_runtime = df['runtime'].median()
    print(f"  runtime 中位数: {median_runtime}")
    df['runtime'] = df['runtime'].fillna(median_runtime)
    print(f"  填充后 runtime 缺失数量: {df['runtime'].isna().sum()}")
    return df


def drop_irrelevant_columns(df, columns_to_drop):
    """删除不需要的列"""
    print(f"删除列: {columns_to_drop}")
    df = df.drop(columns=columns_to_drop, errors='ignore')
    print(f"删除后剩余列: {df.columns.tolist()}")
    return df


def clean_movies_data(filepath):
    """完整的数据清洗流程"""
    # 加载数据
    movies = load_data(filepath)

    # 转换预算和收入
    movies = convert_currency_columns(movies, ['budget', 'revenue'])

    # 处理日期
    movies = process_release_date(movies)

    # 解析 JSON 列
    json_cols = ['genres', 'production_companies', 'production_countries', 'spoken_languages']
    for col in json_cols:
        if col in movies.columns:
            movies = parse_json_column(movies, col)

    # 填充 runtime 缺失值
    movies = fill_runtime_missing(movies)

    # 删除高缺失率且不重要的列（示例）
    drop_cols = ['belongs_to_collection', 'homepage', 'tagline', 'overview', 'poster_path', 'video', 'imdb_id',
                 'status', 'original_language', 'original_title']
    movies = drop_irrelevant_columns(movies, drop_cols)

    # 返回清洗后的 DataFrame
    return movies


if __name__ == "__main__":
    # 测试清洗函数
    file_path = r'D:\movie_project\archive\movies_metadata.csv'
    cleaned = clean_movies_data(file_path)
    print("清洗完成，最终形状:", cleaned.shape)
    # 保存为临时文件
    # cleaned.to_csv('cleaned_temp.csv', index=False)
