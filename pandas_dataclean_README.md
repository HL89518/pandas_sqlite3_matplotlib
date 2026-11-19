# README.md

```markdown
# IMDB Box Office Data Cleaning

基于 Pandas + Seaborn 的电影数据集清洗项目。项目读取原始电影数据集 `BoxOfficeCollections.csv`，完成缺失值检查、重复值检查、列名规范化、缺失值填充与分布可视化，最终输出清洗后的 `BoxOfficeCollections_cleaned.csv`，可直接供下游分析脚本使用。

## 项目结构

```
.
├── pandas_dataclean.py                      # 主清洗脚本
├── BoxOfficeCollections.csv                 # 输入：原始电影数据集
├── BoxOfficeCollections_cleaned.csv         # 输出：清洗后的数据集
└── *.png                                    # 输出：缺失值/分布可视化图表
```

## 环境依赖

- Python 3.8+
- pandas
- numpy
- matplotlib
- seaborn

安装依赖：

```bash
pip install pandas numpy matplotlib seaborn
```

## 使用方法

1. 将原始文件 `BoxOfficeCollections.csv` 放在脚本同级目录下。
2. 运行脚本：

```bash
python pandas_dataclean.py
```

3. 脚本会在当前目录生成 `BoxOfficeCollections_cleaned.csv` 及以下图表：
   - `Distribution of votes.png`
   - `IMDb box_office_collection.png`
   - `Distribution of imdb_rating.png`
   - `Distribution of IMDb metascore.png`

## 数据集字段

原始数据集共 **1378 行 × 13 列**：

| 字段 | 说明 |
|------|------|
| Movie | 电影名称 |
| Year | 上映年份 |
| Score | 综合评分 |
| Adjusted Score | 调整后评分 |
| Director | 导演 |
| Cast | 主演 |
| Consensus | 剧情简介 |
| Box Office Collection | 票房（美元） |
| Imdb_genre | IMDb 类型 |
| IMDB Rating | IMDb 评分 |
| metascore | Metascore 评分 |
| time_minute | 片长（分钟） |
| Votes | 投票数 |

## 清洗步骤

| 编号 | 步骤 | 说明 |
|------|------|------|
| #1 | 加载并预览数据 | `read_csv` + `head()` + `info()` |
| #2 | 核心检查 | 缺失值统计、重复行检查、列名规范化（`strip().lower().replace(' ', '_')`） |
| #3 | 删除缺失值最多的行 | 统计每行空值数，删除空值数达到最大值的行 |
| #4 | 清洗后 info 复查 | 确认删除结果与剩余缺失值 |
| #5 | `director` 列 | 缺失 1 个，填充 `'unknown'` |
| #6 | `cast` 列 | 缺失 11 个，填充 `'unknown'` |
| #7 | `imdb_genre` 列 | 缺失 343 个，填充 `'unknown'` |
| #8 | `time_minute` 列 | 缺失 351 个，填充默认值 `60` |
| #9 | `votes` 列 | 先按 `imdb_genre` 分组用中位数填充，`unknown` 组再用全局中位数填充；填充前绘制分布图 |
| #10 | `box_office_collection` 列 | 按 `imdb_genre` 分组用中位数填充；填充前绘制分布图 |
| #11 | `imdb_rating` 列 | 按 `imdb_genre` 分组用中位数填充，`unknown` 组用全局中位数；填充前绘制分布图 |
| #12 | `metascore` 列 | 按 `imdb_genre` 分组用中位数填充，`unknown` 组用全局中位数；填充前绘制分布图 |
| #13 | 清洗后总复查 | 确认所有列无缺失值 |
| #14 | 保存并回读 | 输出 `BoxOfficeCollections_cleaned.csv` 并验证 |

## 清洗前后对比

| 指标 | 清洗前 | 清洗后 |
|------|--------|--------|
| 行数 | 1378 | 1367 |
| 列数 | 13 | 13 |
| 缺失值总数 | 约 2300+ | 0 |
| 重复行 | 0 | 0 |
| 列名格式 | 含空格、大小写不一 | 全部小写 + 下划线 |

## 缺失值处理策略

| 列 | 缺失数 | 处理方式 |
|----|--------|----------|
| director | 1 | 填充 `'unknown'` |
| cast | 11 | 填充 `'unknown'` |
| imdb_genre | 343 | 填充 `'unknown'` |
| time_minute | 351 | 填充默认值 `60` |
| votes | 352 | 按类型中位数填充，`unknown` 组用全局中位数 |
| box_office_collection | 405 | 按类型中位数填充 |
| imdb_rating | 352 | 按类型中位数填充，`unknown` 组用全局中位数 |
| metascore | 441 | 按类型中位数填充，`unknown` 组用全局中位数 |

## 可视化说明

- 在填充 `votes`、`box_office_collection`、`imdb_rating`、`metascore` 之前，分别用 `sns.histplot(..., kde=True)` 绘制分布图，便于观察数据偏态。
- 图表通过 `plt.savefig()` 保存为 PNG 后再 `plt.show()`。

## 与下游分析的关系

本脚本输出的 `BoxOfficeCollections_cleaned.csv` 是分析脚本 `sqlite3_data_analysis.py` 的输入文件。完整流程：

```
BoxOfficeCollections.csv
        │  pandas_dataclean.py
        ▼
BoxOfficeCollections_cleaned.csv
        │  sqlite3_data_analysis.py
        ▼
IMDB_box_office.db + 分析图表 PNG
```

## 备注

- 脚本中 `plt.savefig(...)plt.show()` 有一处缺少换行（`#12` 的 metascore 图表），建议改为两行分别调用，避免语法问题。
- `from operator import truediv` 与 `import numpy as np` 在脚本中未实际使用，可删除以保持整洁。
- 使用中位数填充是基于"数据偏态、存在极端值"的考虑，比均值更稳健。
```

---

如果希望把两个项目的 README 合并成一个**总仓库 README**（包含清洗 + 分析完整流程），或需要补充 **License、Contributing、截图展示** 等章节，告诉我即可调整。