# 电影行业数据分析仪表盘

## 项目简介

本项目基于 Kaggle 的 The Movies Dataset，使用 Python 完成数据清洗、特征工程和多表关联，并通过 Tableau 构建交互式仪表盘，从类型占比、票房预算关系、行业趋势、商业回报、口碑演变、演员价值六大维度拆解电影行业数据，为电影投资、创作、宣发提供数据支撑。

## 数据来源

- **数据集名称**：The Movies Dataset  
- **来源**：[Kaggle - The Movies Dataset](https://www.kaggle.com/datasets/rounakbanik/the-movies-dataset)  
- **包含文件**：
  - `movies_metadata.csv`：45,466 部电影的基本信息（预算、票房、类型、评分等）
  - `credits.csv`：演职人员信息（演员、导演）
  - `keywords.csv`：电影关键词
  - `ratings_small.csv`：用户评分数据（小规模）

## 技术栈

| 阶段 | 工具 | 说明 |
|------|------|------|
| 数据清洗与特征工程 | Python (Pandas, NumPy, Ast) | 解析 JSON 嵌套字段、处理缺失值、多表关联、衍生指标 |
| 可视化分析 | Tableau Public | 构建交互式仪表盘，支持多维度筛选联动 |
| 版本控制 | Git & GitHub | 代码托管与项目管理 |

## 数据处理流程

### 1. 数据清洗（data_cleaning.py）
- 转换 `budget`、`revenue` 为数值类型，处理逗号和美元符号
- 解析 `genres`、`production_companies` 等 JSON 字段，提取类型、制片公司等信息
- 转换 `release_date` 为日期格式，提取年份、月份
- 用中位数填充 `runtime` 缺失值
- 删除高缺失率且无关的列（如 `homepage`、`tagline`）

### 2. 特征工程（feature_engineering.py）
- 财务特征：`profit = revenue - budget`、`roi = profit / budget`（预算 > 0）
- 时间特征：`season`（季节）、`weekday`（星期几）、`is_weekend`（是否周末）
- 分段编码：`budget_bin`、`rating_bin`、`runtime_bin`
- 多表关联：
  - 关联 `credits.csv`，提取导演（`director`）和主演列表（`main_cast`）
  - 关联 `keywords.csv`，提取关键词列表（`keywords_list`）
  - 关联 `ratings_small.csv`，计算用户平均评分和评分人数
- 导出最终宽表：`movies_final_for_tableau.csv`（46,632 行 × 39 列）

### 3. 数据验证（temp_test.py）
- 检查最终 CSV 的行数、列数、缺失值分布
- 验证 ROI 等关键指标在合理范围内

## 可视化仪表盘

仪表盘包含 **7 张核心图表**，从六大维度拆解电影行业数据，支持年份、类型、预算分段等多维度筛选联动。

| 序号 | 图表名称 | 图表类型 | 核心分析维度 |
|------|----------|----------|--------------|
| 1 | 电影类型占比 | 饼图 | 市场结构：不同类型电影的市场份额 |
| 2 | 预算 - 票房关系 | 散点图 + 趋势线 | 商业回报：预算与票房的相关性 |
| 3 | 年度票房趋势 | 折线图 | 行业趋势：票房增长规律与关键节点 |
| 4 | 导演 ROI 排行 | 条形图 | 商业回报：导演的投资回报率表现 |
| 5 | 评分分布 | 直方图 | 口碑特征：电影评分的分布规律 |
| 6 | 电影热度与口碑演变 | 双轴折线图 | 行业趋势：热度与口碑的长期演变 |
| 7 | 演员影响力 | 散点图 | 演员价值：票房号召力与口碑价值的关系 |

### 图表详细解析

#### 1. 电影类型占比（饼图）
- **核心发现**：动作片占比 25.82%，是占比最高的类型；科幻片仅占 3.63%，或因制作成本高、创作门槛高导致市场投放较少。

#### 2. 预算 - 票房散点图（含趋势线）
- **核心发现**：预算与票房整体呈正相关，但存在大量离散点——部分低预算电影实现高票房（潜力股），部分高预算电影未达预期（投资风险）。

#### 3. 年度票房趋势（折线图）
- **核心发现**：1990-2020 年票房整体持续增长，2009 年《阿凡达》上映、2010 年 3D 电影爆发、2015 年 IP 电影大年等关键节点印证了技术革新与 IP 开发对行业的驱动作用。

#### 4. 导演 ROI 排行（条形图）
- **核心发现**：Oren Peli 以 ROI 约 6,444 倍领跑，Daniel Myrick、Morgan Spurlock 等中小成本导演紧随其后，头部高 ROI 导演是电影行业的核心商业资产。

#### 5. 评分分布（直方图）
- **核心发现**：评分集中在 6-7 分区间，呈现“中间多、两头少”的正态分布特征，高分（8 分+）和低分（4 分-）电影占比极少。

#### 6. 电影热度与口碑演变（双轴折线图）
- **核心发现**：口碑长期维持在 4.5-6 分区间，相对稳定；电影数量与票房呈爆发式增长，印证电影行业工业化、规模化的发展趋势。

#### 7. 演员影响力（散点图）
- **核心发现**：通过四象限划分演员类型——全能型（高票房+高口碑）、流量型（高票房+中低口碑）、口碑型（低票房+高口碑）、冷门型（双低）。演员的商业价值需结合“票房+口碑”双维度判断。

### 仪表盘截图

![仪表盘概览](images/dashboard_overview.png)

### 在线访问

点击查看 [交互式仪表盘](https://public.tableau.com/views/... )（请替换为你的 Tableau Public 链接）

## 项目结构
movie-industry-analytics/
│
├── data/                          # 原始数据（不包含在仓库中，需自行下载）
├── scripts/                       # Python 脚本
│   ├── data_cleaning.py           # 数据清洗
│   ├── feature_engineering.py     # 特征工程
│   ├── export_data.py             # 导出 CSV
│   ├── main.py                    # 主控制脚本
│   └── temp_test.py               # 临时验证脚本
│
├── images/                        # 仪表盘截图
│   └── dashboard_overview.png
│
├── tableau/                       # Tableau 工作簿（可选）
│   └── movie_dashboard.twbx
│
├── requirements.txt               # Python 依赖库
└──  README.md                      # 项目说明


## 如何运行本项目

### 1. 环境准备
- 安装 Python 3.8 或更高版本
- 安装依赖库：
  ```bash
  pip install -r requirements.txt
  ```

### 2. 下载数据
- 从 [Kaggle](https://www.kaggle.com/datasets/rounakbanik/the-movies-dataset) 下载数据文件
- 将 `movies_metadata.csv`、`credits.csv`、`keywords.csv`、`ratings_small.csv` 放入 `data/` 目录

### 3. 运行数据处理
```bash
python scripts/main.py
```
运行后会在项目根目录生成 `movies_final_for_tableau.csv`

### 4. 可视化分析
- 打开 Tableau Public 或 Tableau Desktop
- 连接生成的 CSV 文件
- 参考项目说明创建 7 张核心图表或直接使用提供的 `.twbx` 工作簿

## 依赖库

```
pandas>=1.3.0
numpy>=1.21.0
matplotlib>=3.4.0
seaborn>=0.11.0
```

## 项目亮点

- **数据清洗**：处理 JSON 嵌套字段、缺失值、多表关联，构建可复用的 Python 脚本
- **特征工程**：衍生 15+ 业务指标，包括利润、ROI、季节、分段编码等
- **可视化**：7 张交互图表，覆盖市场结构、商业回报、行业趋势、口碑特征、演员/导演价值六大维度
- **全流程覆盖**：从原始数据到交互仪表盘的完整分析链路

## 核心洞察总结

| 维度 | 核心结论 |
|------|----------|
| 市场结构 | 动作片占比最高（25.82%），科幻片占比最低（3.63%） |
| 商业回报 | 预算与票房正相关，但存在“黑马”与“风险”案例 |
| 行业趋势 | 技术革新（3D、IMAX）和 IP 开发驱动票房持续增长 |
| 导演价值 | 中小成本导演 ROI 表现突出，是行业核心商业资产 |
| 口碑特征 | 评分呈正态分布，6-7 分为主流区间 |
| 演员价值 | 需结合“票房+口碑”双维度判断，可分为全能型、流量型、口碑型、冷门型 |

## 作者

[你的姓名]  
[GitHub 主页链接]  


## 许可证

本项目仅供学习交流使用，数据来源于 Kaggle，遵循 Kaggle 的许可协议。
