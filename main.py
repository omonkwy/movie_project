#按顺序调用各个模块，这样便于控制流程
# main.py
from data_cleaning import clean_movies_data
from feature_engineering import engineer_features
from export_data import export_to_csv

if __name__ == "__main__":
    raw_data_path = r'D:\movie_project_pycharm\archive\movies_metadata.csv'      # 原始电影主表
    credits_path = r'D:\movie_project_pycharm\archive\credits.csv'               # 演职员表
    keywords_path = r'D:\movie_project_pycharm\archive\keywords.csv'             # 关键词表
    ratings_path = r'D:\movie_project_pycharm\archive\ratings_small.csv'         # 评分表（小规模）
    output_path = r'D:\movie_project_pycharm\movies_final_for_tableau.csv' # 输出路径
    # ==========================================

    # 1. 清洗数据
    cleaned_movies = clean_movies_data(raw_data_path)

    # 2. 特征工程（关联辅助表）
    final_movies = engineer_features(cleaned_movies, credits_path, keywords_path, ratings_path)

    # 3. 导出为 CSV
    export_to_csv(final_movies, output_path)

    print("全部流程执行完毕，最终数据已保存至:", output_path)
