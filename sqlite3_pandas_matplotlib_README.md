# README.md

```markdown
# IMDB Box Office Data Analysis

基于 SQLite + Pandas + Matplotlib 的电影票房与 IMDb 评分数据分析项目。项目读取清洗后的电影数据集，导入 SQLite 数据库，通过 SQL 聚合查询完成 9 组分析，并用 Matplotlib 生成可视化图表。

## 项目结构

```
.
├── sqlite3_data_analysis.py              # 主分析脚本
├── BoxOfficeCollections_cleaned.csv      # 输入：清洗后的电影数据集
├── IMDB_box_office.db                    # 输出：SQLite 数据库（脚本自动生成）
└── *.png                                 # 输出：分析图表（脚本自动生成）
```

## 环境依赖

- Python 3.8+
- pandas
- matplotlib

安装依赖：

```bash
pip install pandas matplotlib
```

> `sqlite3`、`os`、`textwrap` 为 Python 标准库，无需额外安装。

## 使用方法

1. 将 `BoxOfficeCollections_cleaned.csv` 放在脚本同级目录下。
2. 运行脚本：

```bash
python sqlite3_data_analysis.py
```

3. 脚本会自动创建 `IMDB_box_office.db`，并在当前目录生成所有 PNG 图表。

## 数据集字段

| 字段 | 说明 |
|------|------|
| movie | 电影名称 |
| year | 上映年份 |
| score | 综合评分 |
| adjusted_score | 调整后评分 |
| director | 导演 |
| cast | 主演 |
| consensus | 剧情简介 |
| box_office_collection | 票房（美元） |
| imdb_genre | IMDb 类型 |
| imdb_rating | IMDb 评分 |
| metascore | Metascore 评分 |
| time_minute | 片长（分钟） |
| votes | 投票数 |

共 1367 条记录。

## 分析内容

| 编号 | 分析主题 | 图表文件 |
|------|----------|----------|
| #1 | 读取并预览数据集 | — |
| #2 | 创建 SQLite 数据库与 `movies` 表 | — |
| #3 | IMDb 评分 Top 10 电影（水平柱状图） | `Top_10_IMDb_Rated Movies.png` |
| #4 | 票房 Top 10 电影（水平柱状图 + 竖向柱状图） | `Top_10_Highest_Grossing_Movies_1.png`、`Top_10_Highest_Grossing_Movies_2.png` |
| #5 | 各类型平均票房（柱状图） | `Average_Box_Office_Collection_by_Genre.png` |
| #6 | 每年上映电影数量（折线图） | `Number of Movies by Year.png` |
| #7 | 每年平均 IMDb 评分趋势（折线图） | `IMDB rating trend by year.png` |
| #8 | 低评分但高票房电影（水平柱状图） | `low_rated but High_earning Movies.png` |
| #9 | 电影数量最多的类型 Top 10（柱状图） | `Top 10 genre by movie count.png` |

## 主要发现

- **IMDb 评分最高**：12 Angry Men、The Dark Knight、The Lord of the Rings: The Return of the King（均为 9.0 分）。
- **票房最高**：Avengers: Endgame（约 27.98 亿美元）。
- **平均票房最高类型**：Sci-Fi（约 3.51 亿美元），其次为 Adventure、Comedy。
- **电影数量最多类型**：Comedy（382 部），其次为 unknown、Drama。
- **矛盾现象**：存在多部 IMDb 评分低于 6.0 但票房超过 1 亿美元的电影（如 Casino Royale、Cinderella），可能反映营销、明星效应或观众与影评人的口味差异。
- **年度趋势**：电影产量在 2019 年达到峰值（74 部），2020–2022 年受疫情影响明显下降。

## 可视化说明

- 柱状图数值默认显示在柱子末端；部分图表（如 #9）已改为在柱子**水平居中**位置显示。
- 柱状图通过 `plt.ylim` / `plt.xlim` 调整坐标范围，使差异更直观。
- 电影名过长时使用 `textwrap.fill` 自动换行（如 #4 竖向柱状图）。
- 所有图表通过 `plt.savefig()` 保存为 PNG。

## 备注

- 脚本中 `conn.close()` 被注释，数据库连接在程序结束时自动释放；如需显式关闭可取消注释。
- `plt.tight_layout` 需带括号调用（`plt.tight_layout()`）才能生效，脚本中部分位置已修正。
```

---

如果希望 README 更精简（例如只保留简介、运行方式、分析列表），或需要补充 **License、Contributing、截图展示** 等章节，告诉我即可调整。