#创建特征工程模块
"""
添加财务指标（利润、ROI）

对连续变量进行分段（预算、评分、时长）

从日期中提取更多时间特征（季节、周末等）

关联其他数据表（credits.csv、keywords.csv、ratings_small.csv）以获取导演、主演、关键词等信息

为分类变量创建虚拟变量（可选）
"""
# feature_engineering.py
import pandas as pd
import numpy as np
import ast
import os


import numpy as np

def add_financial_features(df):
    df['profit'] = df['revenue'] - df['budget']
    # 只计算预算 >= 1000 美元的电影的 ROI
    df['roi'] = np.where(df['budget'] >= 1000, df['profit'] / df['budget'], np.nan)
    return df


def add_time_features(df):
    """从 release_date 提取更多时间特征"""
    print("添加时间特征...")
    # 季节：3-5月春，6-8月夏，9-11月秋，12-2月冬
    df['season'] = df['release_month'].map({
        3: 'Spring', 4: 'Spring', 5: 'Spring',
        6: 'Summer', 7: 'Summer', 8: 'Summer',
        9: 'Fall', 10: 'Fall', 11: 'Fall',
        12: 'Winter', 1: 'Winter', 2: 'Winter'
    }).fillna('Unknown')
    # 是否周末（周六、周日）
    if 'release_day' in df.columns:
        df['is_weekend'] = df['release_day'].isin([5, 6])  # 0=周一，6=周日，此处需确认实际映射，暂时简单处理
    # 实际上 release_day 是日期中的日，不是星期几，需要重新计算星期几
    # 从 release_date 提取星期几
    df['weekday'] = df['release_date'].dt.dayofweek  # 0=周一, 6=周日
    df['is_weekend'] = df['weekday'].isin([5, 6])
    print(f"  季节分布: {df['season'].value_counts().to_dict()}")
    return df


def discretize_columns(df):
    """对连续变量进行分段"""
    print("添加分段特征...")
    # 预算分段
    df['budget_bin'] = pd.cut(df['budget'],
                              bins=[0, 1e6, 1e7, 1e8, np.inf],
                              labels=['<1M', '1M-10M', '10M-100M', '>100M'])
    # 收入分段
    df['revenue_bin'] = pd.cut(df['revenue'],
                               bins=[0, 1e6, 1e7, 1e8, np.inf],
                               labels=['<1M', '1M-10M', '10M-100M', '>100M'])
    # 评分分段
    df['rating_bin'] = pd.cut(df['vote_average'],
                              bins=[0, 4, 6, 8, 10],
                              labels=['Poor', 'Fair', 'Good', 'Excellent'])
    # 时长分段
    df['runtime_bin'] = pd.cut(df['runtime'],
                               bins=[0, 90, 120, 150, np.inf],
                               labels=['Short', 'Medium', 'Long', 'Very Long'])
    print("分段特征添加完成")
    return df


def load_credits(filepath):
    """加载演职员表"""
    print("加载演职员数据...")
    credits = pd.read_csv(filepath, low_memory=False)
    print(f"  credits 形状: {credits.shape}")
    return credits


def parse_credits_json(credits_df):
    """解析 credits 中的 cast 和 crew 列，提取导演和主演"""
    print("解析 credits JSON...")

    # 解析 cast 列，提取前3位演员
    def extract_cast(cast_str):
        if pd.isna(cast_str):
            return None
        try:
            cast_list = ast.literal_eval(cast_str)
            if isinstance(cast_list, list):
                actors = [item.get('name', '') for item in cast_list[:3] if isinstance(item, dict)]
                return actors if actors else None  # 如果没有有效演员，返回 None
            else:
                return None
        except:
            return None

    # 解析 crew 列，提取导演（job == 'Director'）
    def extract_director(crew_str):
        if pd.isna(crew_str):
            return None
        try:
            crew_list = ast.literal_eval(crew_str)
            if isinstance(crew_list, list):
                for item in crew_list:
                    if isinstance(item, dict) and item.get('job') == 'Director':
                        return item.get('name', '')
            return None
        except:
            return None

    credits_df['main_cast'] = credits_df['cast'].apply(extract_cast)
    credits_df['director'] = credits_df['crew'].apply(extract_director)
    # 只保留需要的列，并确保 id 类型一致（转为字符串）
    credits_df['id'] = credits_df['id'].astype(str)
    credits_slim = credits_df[['id', 'director', 'main_cast']]
    print("导演和主演提取完成")
    return credits_slim


def load_keywords(filepath):
    """加载关键词表"""
    print("加载关键词数据...")
    keywords = pd.read_csv(filepath, low_memory=False)
    print(f"  keywords 形状: {keywords.shape}")
    return keywords


def parse_keywords(keywords_df):
    """解析 keywords 列，提取前5个关键词"""

    def extract_keywords(kw_str):
        if pd.isna(kw_str):
            return []
        try:
            kw_list = ast.literal_eval(kw_str)
            if isinstance(kw_list, list):
                return [item.get('name', '') for item in kw_list[:5] if isinstance(item, dict)]
            else:
                return []
        except:
            return []

    keywords_df['keywords_list'] = keywords_df['keywords'].apply(extract_keywords)
    keywords_df['id'] = keywords_df['id'].astype(str)
    keywords_slim = keywords_df[['id', 'keywords_list']]
    print("关键词提取完成")
    return keywords_slim


def load_ratings(filepath):
    """加载评分数据，计算每个电影的平均评分和评分人数"""
    print("加载评分数据...")
    ratings = pd.read_csv(filepath, low_memory=False)
    print(f"  ratings 形状: {ratings.shape}")
    # 计算平均评分和评分人数
    movie_ratings = ratings.groupby('movieId').agg(
        user_rating_mean=('rating', 'mean'),
        user_rating_count=('rating', 'count')
    ).reset_index()
    # 将 movieId 转为字符串，与主表 id 匹配
    movie_ratings['movieId'] = movie_ratings['movieId'].astype(str)
    return movie_ratings


def merge_auxiliary_data(main_df, credits_df, keywords_df, ratings_df):
    """将演职员、关键词、用户评分等关联到主表"""
    print("关联辅助数据...")
    # 关联 credits
    df = main_df.merge(credits_df, on='id', how='left')
    print(f"  关联 credits 后形状: {df.shape}")
    # 关联 keywords
    df = df.merge(keywords_df, on='id', how='left')
    print(f"  关联 keywords 后形状: {df.shape}")
    # 关联 ratings
    df = df.merge(ratings_df, left_on='id', right_on='movieId', how='left')
    # 删除多余的 movieId 列
    df = df.drop(columns=['movieId'], errors='ignore')
    print(f"  关联 ratings 后形状: {df.shape}")
    return df


def engineer_features(cleaned_df, credits_path, keywords_path, ratings_path):
    """特征工程主函数"""
    print("=" * 50)
    print("开始特征工程")
    print("=" * 50)

    # 1. 添加财务特征
    df = add_financial_features(cleaned_df)

    # 2. 添加时间特征
    df = add_time_features(df)

    # 3. 添加分段特征
    df = discretize_columns(df)

    # 4. 加载并处理辅助数据
    # 注意：如果文件不存在或不需要，可以注释掉
    # 这里假设文件在原始数据目录下，请根据实际路径调整
    credits_df = load_credits(credits_path)
    credits_slim = parse_credits_json(credits_df)

    keywords_df = load_keywords(keywords_path)
    keywords_slim = parse_keywords(keywords_df)

    ratings_df = load_ratings(ratings_path)

    # 5. 关联辅助数据
    df = merge_auxiliary_data(df, credits_slim, keywords_slim, ratings_df)

    # 6. 可选：为分类变量创建虚拟变量（如 genres_primary）
    # 注意虚拟变量会显著增加列数，根据 Tableau 使用需求决定
    # 此处暂不创建，以免列数过多，可以在 Tableau 中直接使用分类字段

    print("特征工程完成，最终形状:", df.shape)
    return df


# 如果直接运行此模块，可以测试
if __name__ == "__main__":
    # 这里仅为测试示例，实际使用时在 main.py 中调用
    from data_cleaning import clean_movies_data

    raw_path = r'D:\movie_project\archive\movies_metadata.csv'
    credits_path = r'D:\movie_project\archive\credits.csv'
    keywords_path = r'D:\movie_project\archive\keywords.csv'
    ratings_path = r'D:\movie_project\archive\ratings_small.csv'

    # 先清洗
    cleaned = clean_movies_data(raw_path)
    # 再特征工程
    final = engineer_features(cleaned, credits_path, keywords_path, ratings_path)
    print("测试完成")
    
