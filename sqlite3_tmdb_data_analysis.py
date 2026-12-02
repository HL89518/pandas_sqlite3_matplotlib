import  sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

from setuptools.command.rotate import rotate

print('#1')
#loading the cleaned csv file 'tmdb_movies_cleaned'
df=pd.read_csv('tmdb_movies_cleaned.csv')

# ---- 显示设置 ----
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', None)

print('check the dataset')
print(df.head())
print(df.info())

print('------------------------------creating sqlite database and table----------------------------')


print('#2')
# Connect to SQLite (creates a file if it doesn't exist)
conn=sqlite3.connect('IMDB_movies.db')
print(os.getcwd())

# Save DataFrame to a SQL table named 'movies'
rows = df.to_sql('movies',conn,if_exists='replace',index=False)
print(f"写入 {rows} 条记录")
#find the saved location of the database 'IMDB_movies.db'


# 验证
cur=conn.cursor()
cur.execute("select count(*) from movies")
print("数据库内记录数:", cur.fetchone()[0])

# 查看表结构
cur.execute("PRAGMA table_info(movies)")
for col in cur.fetchall():
    print(col)

print("数据库文件路径:", os.path.abspath('IMDB_movies.db'))


print('#3')
query='''select
              title ,
              vote_average
         from 
              movies
         order by
              vote_average desc,
              title asc
         limit 10
 '''

#read the query and store it in a dataframe df
df=pd.read_sql_query(query,conn)
print(df)

'''
                #3

'''

#displying result using horizontal bar chart for top vote_average movies
plt.figure(figsize=(10,6))
bars=plt.barh(df['title'],df['vote_average'],color='skyblue')
plt.xlabel('vote_average')
plt.title('Top 10 vote_average Movies')
plt.gca().invert_yaxis()

# 可选优化：设置X轴范围（如果评分都在8分以上，从0开始看不出差距）
plt.xlim(8, 10) # 或者设置为 plt.xlim(8, 10) 让差异更明显

# 可选优化：在柱子末端显示具体的分数
for bar in bars:
    width = bar.get_width()
    # 在柱子右侧显示分数，保留1位小数
    plt.text(width + 0.1, bar.get_y() + bar.get_height()/2,
             f'{width:.1f}',
             va='center', ha='left', fontsize=10)

plt.tight_layout()
plt.savefig('ss1_Top_10_vote_average Movies.png')
plt.show()
#conn.close()

print('#4')
query='''
    select 
        title ,
        revenue
    from
        movies
    order by
        revenue desc,
        title asc
    limit 10
'''
#read the query and store it in a dataframe df
df=pd.read_sql_query(query,conn)
print(df)

'''
            #4
                                        title     revenue
            0                      Avatar  2787965087
            1                     Titanic  1845034188
            2                The Avengers  1519557910
            3              Jurassic World  1513528810
            4                   Furious 7  1506249360
            5     Avengers: Age of Ultron  1405403694
            6                      Frozen  1274219009
            7                  Iron Man 3  1215439994
            8                     Minions  1156730962
            9  Captain America: Civil War  1153304495           

'''

#displying result using horizontal bar chart for top revenue movies
plt.figure(figsize=(10,6))
bars=plt.barh(df['title'],df['revenue'],color='blue')
plt.xlabel('revenue')
plt.ylabel('title')
plt.title('Top 10 Highest revenue Movies')
plt.gca().invert_yaxis()

# 可选优化：设置X轴范围
plt.xlim(0.5e+09, 3e+09) # 或者设置x坐标的起止值
plt.grid(axis='x', linestyle='--', alpha=0.7)
# 可选优化：在柱子末端显示具体的分数
for bar in bars:
    width = bar.get_width()
    # 在柱子右侧显示分数，保留1位小数
    plt.text(width + 0.1e+08 , bar.get_y() + bar.get_height()/2,
             f'{width:,.1f}',
             va='center', ha='left', fontsize=10)

plt.tight_layout()
plt.savefig('ss2_Top_10_Highest_revenue_Movies_1.png')
plt.show()

import textwrap

#X,Y互换,变成竖放的柱状图
plt.figure(figsize=(12,6))
# 将每个电影名按 12 个字符换行
labels = [textwrap.fill(m, width=12) for m in df['title']]
bars=plt.bar(labels,df['revenue'],color='blue')  #bar与上面barh的差异，数值轴在Y轴上
plt.ylabel('revenue')
plt.xlabel('title')
plt.title('Top 10 Highest revenue Movies')
#plt.gca().invert_yaxis()  #

# 可选优化：设置y轴范围
plt.ylim(0.5e+09, 3e+09)
plt.grid(axis='y', linestyle='--', alpha=0.7)

# 可选优化：在柱子末端显示具体的值
for bar in bars:
    height = bar.get_height() #width()变成height()
    # 在柱子上方显示值
    plt.text(bar.get_x(),height + 0.3e+08 ,   #文字显示的位置（x,y坐标）
             f'{height:,}',
             va='bottom', ha='left', fontsize=10)   #让文字底部贴着坐标点。

plt.tight_layout()
plt.savefig('ss3_Top_10_Highest_revenue_Movies_2.png')
plt.show()

print('#5')
print('===================Number of Movies Released Per Year=================')
# This plot shows the count of movies released each year.

query = '''
select 
    strftime('%Y', release_date) as year,
    count(title) as [number of movies]
from 
    movies
group by 
    year
order by
    year
'''
# read the query and store it in a dataframe df
df = pd.read_sql_query(query, conn)
print(df)

'''
                year  number of movies
            0   1916                 1
            1   1925                 1
            2   1927                 1
            3   1929                 2
            4   1930                 1
            ..   ...               ...
            85  2013               231
            86  2014               238
            87  2015               216
            88  2016               104
            89  2017                 1

'''

plt.figure(figsize=(12, 6))
plt.plot(df['year'], df['number of movies'], marker='o', linestyle='-', color='green')
plt.xlabel('Year')
plt.ylabel('Number of Movies')
plt.title('Number of Movies by Year')
#plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.grid(True)
plt.xticks(rotation=45, fontsize=6)
plt.tight_layout()
plt.savefig('ss4_Number of Movies by Year.png')
plt.show()

print('#6')
print('=======================Average vote_average by Year======================')
query = '''
select
    strftime('%Y', release_date) as year,
    round(avg(vote_average),2) as average_vote_average
from
    movies
group by
    year
order by
    year
'''
# read the query and store it in a dataframe df
df = pd.read_sql_query(query, conn)
print(df)

'''
#6
            =======================Average vote_average by Year======================
                year  average_vote_average
            0   1916                  7.40
            1   1925                  7.00
            2   1927                  8.00
            
            3   1929                  6.30
            4   1930                  6.10
            ..   ...                   ...
            85  2013                  6.09
            86  2014                  5.58
            87  2015                  5.59
            88  2016                  5.83
            89  2017                  7.40
            
            [90 rows x 2 columns]

'''

plt.figure(figsize=(12, 6))
plt.plot(df['year'], df['average_vote_average'], marker='o', linestyle='-', color='purple')
plt.xlabel('Year')
plt.ylabel('average_vote_average')
plt.title('tmdb_average_vote_average by year')
plt.grid(True)
plt.xticks(rotation=45, fontsize=6)
plt.tight_layout()
plt.savefig('ss5_tmdb_average_vote_average.png')
plt.show()


print('#8')
print('=====================Low-Rated but High-Earning Movies===================')
'''This query explores an interesting contradiction — movies that received poor IMDb ratings (below 6.0) yet managed to earn over $100 million at the box office. These could represent strong marketing, star power, or audience divergence from critics.'''
query='''
select
    title,
    vote_average,
    revenue
from 
    movies
where
    vote_average<6 and revenue >500000000
order by
    revenue desc
'''

#read the query and store it in a dataframe df
df = pd.read_sql_query(query, conn)
print(df)

'''
                #8
                =====================Low-Rated but High-Earning Movies===================
                                                                 title  vote_average     revenue
                0                      Transformers: Age of Extinction           5.8  1091405097
                1                                         Spider-Man 3           5.9   890871626
                2                              The Secret Life of Pets           5.9   875958308
                3                   Batman v Superman: Dawn of Justice           5.7   873260194
                4   Indiana Jones and the Kingdom of the Crystal Skull           5.7   786636033
                5                                                 2012           5.6   769653595
                6                                        Suicide Squad           5.9   745000000
                7                          The Twilight Saga: New Moon           5.6   709827462
                8                           The Twilight Saga: Eclipse           5.8   698491347
                9                                 Fifty Shades of Grey           5.2   571006128
                10                                          The Smurfs           5.5   563749323
                11                                              Cars 2           5.8   559852396
                12                              Mission: Impossible II           5.9   546388105
'''

plt.figure(figsize=(12,6))
labels = [textwrap.fill(m, width=12) for m in df['title']]
bars=plt.barh(labels,df['revenue'],color='orange')

plt.xlabel('revenue(USD)')
plt.title('low_rated but High_earning Movies')
plt.gca().invert_yaxis()

# 可选优化：设置x轴范围
plt.xlim(5e+08, 12e+08) # 或者设置x坐标的起止值
plt.grid(axis='x', linestyle='--', alpha=0.7)
plt.yticks(rotation=45, fontsize=6)
# 可选优化：在柱子末端显示具体的分数
for bar in bars:
    width = bar.get_width()
    # 在柱子右侧显示分数，保留1位小数
    plt.text(width + 0.2e+08 , bar.get_y() + bar.get_height()/2,
             f'{width:,.1f}',
             va='center', ha='left', fontsize=10)



plt.tight_layout()
plt.savefig('ss6_low_rated but High_earning Movies.png')
plt.show()


print('交换X.Y轴')
plt.figure(figsize=(14,8))
bars=plt.bar(labels,df['revenue'],color='green')

plt.ylabel('revenue(USD)')
plt.xlabel('title')
plt.title('low_rated but High_earning Movies(H)')
plt.gca().invert_xaxis()

# 可选优化：设置y轴范围
plt.ylim(5e+08, 12e+08) # 或者设置y坐标的起止值
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.xticks(rotation=90,fontsize=8)
# 可选优化：在柱子末端显示具体的分数
for bar in bars:
    width = bar.get_width()
    height=bar.get_height()
    # 在柱子右侧显示分数，保留1位小数
    plt.text(bar.get_x()+width/2, height+0.1e+08,
             f'{height:,.0f}',
             va='bottom', ha='center', fontsize=7)

plt.tight_layout()
plt.savefig('ss7_low_rated but High_earning Movies(V).png')
plt.show()


print('#9')
print('=============genres=============')
import json
df=pd.read_sql_query('select genres from movies',conn) #读入数据

def parse_genres(x):
    try:
        return [g['name'] for g in json.loads(x)] # 只取 name 字段
    except(TypeError,json.JSONDecodeError):
        return []

df['genre_list']=df['genres'].apply(parse_genres)

df_exploded=df.explode('genre_list')  #把列表拆成多行，一部多类型电影会变成多行记录,展开：一行电影 -> 多行（每行一个类型）
genre_counts=df_exploded['genre_list'].value_counts() #统计每个类型出现次数，默认降序
print(type(genre_counts))
print(genre_counts)

# 如果需要 DataFrame 形式
genre_df = genre_counts.reset_index()
genre_df.columns = ['genre', 'count']
print(genre_df)

plt.figure(figsize=(14,8))
bars=plt.bar(genre_df['genre'],genre_df['count'],color='blue')

plt.ylabel('count')
plt.xlabel('genre')
plt.title('the count of each genre of movie')
#plt.gca().invert_xaxis()

# 可选优化：设置y轴范围
plt.ylim(0, 2500) # 或者设置y坐标的起止值
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.xticks(rotation=45,fontsize=8)
# 可选优化：在柱子末端显示具体的分数
for bar in bars:
    width = bar.get_width()
    height=bar.get_height()
    # 在柱子右侧显示分数，保留1位小数
    plt.text(bar.get_x()+width/2, height+20,
             f'{height:,.0f}',
             va='bottom', ha='center', fontsize=7)

plt.tight_layout()
plt.savefig('ss8_the count of each genre of movie.png')
plt.show()
