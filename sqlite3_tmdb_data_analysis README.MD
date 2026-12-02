# TMDB 电影数据分析程序 README

## 项目概述

本程序是一个基于 **Python** 的 TMDB 电影数据集分析工具。程序读取清洗后的电影数据 CSV 文件，将其导入 SQLite 数据库，并通过 SQL 查询与 Matplotlib 可视化，完成多项电影数据的统计与图表输出。分析涵盖评分排名、票房排名、年度上映数量、年度平均评分、低分高票房现象以及类型分布等维度。

## 主要功能

程序按编号顺序执行以下分析任务，每项任务均输出查询结果表格并保存对应图表：

| 编号 | 分析内容 | 输出图表文件 |
|------|----------|--------------|
| #1 | 加载并检查 `tmdb_movies_cleaned.csv` 数据集 | — |
| #2 | 创建 SQLite 数据库 `IMDB_movies.db` 并写入 `movies` 表，验证记录数与表结构 | — |
| #3 | 查询评分最高的 10 部电影，绘制水平条形图 | `ss1_Top_10_vote_average Movies.png` |
| #4 | 查询票房最高的 10 部电影，分别绘制水平条形图与竖放柱状图 | `ss2_Top_10_Highest_revenue_Movies_1.png`、`ss3_Top_10_Highest_revenue_Movies_2.png` |
| #5 | 统计每年上映电影数量，绘制折线图 | `ss4_Number of Movies by Year.png` |
| #6 | 统计每年平均评分，绘制折线图 | `ss5_tmdb_average_vote_average.png` |
| #8 | 筛选评分低于 6.0 且票房超过 5 亿美元的电影，分别绘制水平与垂直条形图 | `ss6_low_rated but High_earning Movies.png`、`ss7_low_rated but High_earning Movies(V).png` |
| #9 | 解析 `genres` JSON 字段，统计各类型电影数量并绘制柱状图 | `ss8_the count of each genre of movie.png` |

> 注：程序中编号从 #1 跳至 #8（缺少 #7），属于原始脚本的编号方式，不影响运行。

## 环境依赖

运行前需安装以下 Python 库：

```bash
pip install pandas matplotlib
```

- `sqlite3`、`os`、`json`、`textwrap` 为 Python 标准库，无需额外安装。
- 脚本中 `from setuptools.command.rotate import rotate` 为未使用的导入，可删除。

## 数据准备

1. 将清洗后的数据文件命名为 **`tmdb_movies_cleaned.csv`**，放置于脚本同一目录下。
2. 该 CSV 至少需包含以下字段：
   - `title`（电影名称）
   - `vote_average`（平均评分）
   - `revenue`（票房收入）
   - `release_date`（上映日期，格式需能被 SQLite 的 `strftime('%Y', ...)` 解析）
   - `genres`（JSON 格式的类型信息，如 `[{"id": 28, "name": "Action"}, ...]`）

## 运行方式

```bash
python sqlite3_tmdb_data_analysis.py
```

程序将在当前工作目录生成：
- SQLite 数据库文件 **`IMDB_movies.db`**（若已存在则替换 `movies` 表）
- 上述 8 张 PNG 图表文件

运行时控制台会打印各步骤的查询结果与数据库路径信息，便于核对。

## 关键实现说明

### 数据库导入
使用 `pandas.DataFrame.to_sql()` 将 DataFrame 写入 SQLite，`if_exists='replace'` 表示每次运行重建表。注意：`to_sql()` 的返回值在旧版 pandas 中为 `None`，脚本中 `rows = df.to_sql(...)` 后打印“写入 {rows} 条记录”可能显示 `None`，属正常现象，实际记录数可通过后续 `SELECT count(*)` 验证。

### 图表优化
- 评分图将 X 轴范围设为 `(8, 10)`，以突出高分电影间的差异。
- 票房图将 Y 轴（竖放图）或 X 轴（水平图）起点设为 `0.5e+09`，避免从 0 开始导致差异不明显。
- 电影名称使用 `textwrap.fill(width=12)` 换行，防止标签重叠。
- 柱状图末端标注具体数值，便于阅读。

### 类型统计
通过 `json.loads()` 解析 `genres` 字段，用 `explode()` 将一部多类型电影拆分为多行，再用 `value_counts()` 统计各类型出现次数。

## 注意事项

- 脚本中 `#conn.close()` 被注释，数据库连接在程序结束时由 Python 自动回收；如需显式关闭，可取消注释。
- 若 CSV 中 `release_date` 存在空值或格式异常，`strftime` 结果可能为 `None`，年度统计中会出现空年份行，建议在数据清洗阶段处理。
- 图表保存路径为当前工作目录，若在 IDE 中运行，请确认工作目录与脚本目录一致（脚本已通过 `os.getcwd()` 打印当前路径）。
- 部分图表使用 `plt.show()` 阻塞显示，在无图形界面的服务器环境中可改为 `plt.savefig()` 后注释掉 `plt.show()`。

## 文件清单

| 文件 | 说明 |
|------|------|
| `sqlite3_tmdb_data_analysis.py` | 主分析脚本 |
| `tmdb_movies_cleaned.csv` | 输入数据（需自备） |
| `IMDB_movies.db` | 运行时生成的 SQLite 数据库 |
| `ss1_*.png` ~ `ss8_*.png` | 运行时生成的 8 张分析图表 |