import  sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

print('#1')
#loading the cleaned csv file 'BoxOfficeCollections_cleaned'
df=pd.read_csv('BoxOfficeCollections_cleaned.csv')

# ---- 显示设置 ----
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', None)

print('check the dataset')
print(df.head())

print('------------------------------creating sqlite database and table----------------------------')

'''
                #1
                check the dataset
                                  movie  year  score  adjusted_score             director                                                         cast                                                                                                                      consensus  box_office_collection imdb_genre  imdb_rating  metascore  time_minute     votes
                0               Hot Rod  2007     39          42.918       Akiva Schaffer    Andy Samberg, Jorma Taccone, Bill Hader, Danny R. McBride       For Rod Kimball (Andy Samberg), performing stunts is a way of life, even though he is rather accident-prone. Poor Rod...             14371564.0     Comedy          6.7       43.0         88.0   84956.0
                1            Game Night  2018     85          99.838   John Francis Daley  Jason Bateman, Rachel McAdams, Kyle Chandler, Sharon Horgan          Max and Annie's weekly game night gets kicked up a notch when Max's brother Brooks arranges a murder mystery party...            117378084.0     Comedy          6.9       66.0        100.0  229292.0
                2  The First Wives Club  1996     49          53.174          Hugh Wilson        Goldie Hawn, Bette Midler, Diane Keaton, Maggie Smith     Despondent over the marriage of her ex-husband to a younger woman, a middle-aged divorcée plunges to her death from her...            181489203.0     Comedy          6.4       58.0        103.0   48413.0
                3           Scary Movie  2000     52          54.973  Keenen Ivory Wayans  Shawn Wayans, Marlon Wayans, Cheri Oteri, Shannon Elizabeth  Defying the very notion of good taste, Scary Movie out-parodies the pop culture parodies with a no-holds barred assault on...            277200000.0     Comedy          6.2       48.0         88.0  254927.0
                4              Blockers  2018     84          96.883           Kay Cannon       Leslie Mann, Ike Barinholtz, John Cena, Kathryn Newton                   Julie, Kayla and Sam are three high school seniors who make a pact to lose their virginity on prom night....             94523781.0     Comedy          6.2       69.0        102.0   78498.0
                ------------------------------creating sqlite database and table----------------------------
'''

print('#2')
# Connect to SQLite (creates a file if it doesn't exist)
conn=sqlite3.connect('IMDB_box_office.db')
print(os.getcwd())

# Save DataFrame to a SQL table named 'movies'
rows = df.to_sql('movies',conn,if_exists='replace',index=False)
print(f"写入 {rows} 条记录")
#find the saved location of the database 'IMDB_box_office.db'


# 验证
cur=conn.cursor()
cur.execute("select count(*) from movies")
print("数据库内记录数:", cur.fetchone()[0])

# 查看表结构
cur.execute("PRAGMA table_info(movies)")
for col in cur.fetchall():
    print(col)

print("数据库文件路径:", os.path.abspath('IMDB_box_office.db'))

r'''
            #2
            D:\CS\python\newproject\pandas
            写入 1367 条记录
            数据库内记录数: 1367
            (0, 'movie', 'TEXT', 0, None, 0)
            (1, 'year', 'INTEGER', 0, None, 0)
            (2, 'score', 'INTEGER', 0, None, 0)
            (3, 'adjusted_score', 'REAL', 0, None, 0)
            (4, 'director', 'TEXT', 0, None, 0)
            (5, 'cast', 'TEXT', 0, None, 0)
            (6, 'consensus', 'TEXT', 0, None, 0)
            (7, 'box_office_collection', 'REAL', 0, None, 0)
            (8, 'imdb_genre', 'TEXT', 0, None, 0)
            (9, 'imdb_rating', 'REAL', 0, None, 0)
            (10, 'metascore', 'REAL', 0, None, 0)
            (11, 'time_minute', 'REAL', 0, None, 0)
            (12, 'votes', 'REAL', 0, None, 0)
            数据库文件路径: D:\CS\python\newproject\pandas\IMDB_box_office.db
'''

print('#3')
query='''select
              movie as Movie,
              imdb_rating as IMDB_Rating
         from 
              movies
         order by
              imdb_rating desc,
              movie asc
         limit 10
 '''

#read the query and store it in a dataframe df
df=pd.read_sql_query(query,conn)
print(df)

'''
                #3
                                                               Movie  IMDB_Rating
                0                                       12 Angry Men          9.0
                1                                    The Dark Knight          9.0
                2      The Lord of the Rings: The Return of the King          9.0
                3                                              Fargo          8.9
                4                                          Inception          8.8
                5                     The Good, the Bad and the Ugly          8.8
                6  The Lord of the Rings: The Fellowship of the Ring          8.8
                7              The Lord of the Rings: The Two Towers          8.8
                8                                Friday Night Lights          8.7
                9                                         Invincible          8.7
'''

#displying result using horizontal bar chart for top IMDB_Rating movies
plt.figure(figsize=(10,6))
bars=plt.barh(df['Movie'],df['IMDB_Rating'],color='skyblue')
plt.xlabel('IMDb Ratings')
plt.title('Top 10 IMDb-Rated Movies')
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
plt.savefig('s1_Top_10_IMDb_Rated Movies.png')
plt.show()
#conn.close()

print('#4')
query='''
    select 
        movie as Movie,
        box_office_collection as Box_office_Collections
    from
        movies
    order by
        box_office_collection desc,
        movie asc
    limit 10
'''
#read the query and store it in a dataframe df
df=pd.read_sql_query(query,conn)
print(df)

'''
#4
                                        Movie  Box_office_Collections
                0           Avengers: Endgame            2.797801e+09
                1                   Furious 7            1.516882e+09
                2               Black Panther            1.336494e+09
                3        Beauty and the Beast            1.273109e+09
                4                      Frozen            1.265597e+09
                5               Incredibles 2            1.242805e+09
                6     The Fate of the Furious            1.236704e+09
                7  Captain America: Civil War            1.151919e+09
                8                 Toy Story 4            1.073080e+09
                9                 Toy Story 3            1.068880e+09

'''
#displying result using horizontal bar chart for top-grossing movies
plt.figure(figsize=(10,6))
bars=plt.barh(df['Movie'],df['Box_office_Collections'],color='blue')
plt.xlabel('Movies')
plt.title('Top 10 Highest Grossing Movies')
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
plt.savefig('s2_Top_10_Highest_Grossing_Movies_1.png')
plt.show()

import textwrap

#X,Y互换,变成竖放的柱状图
plt.figure(figsize=(12,6))
# 将每个电影名按 12 个字符换行
labels = [textwrap.fill(m, width=12) for m in df['Movie']]
bars=plt.bar(labels,df['Box_office_Collections'],color='blue')  #bar与上面barh的差异，数值轴在Y轴上
plt.ylabel('Box Office Collections')
plt.xlabel('Movies')
plt.title('Top 10 Highest Grossing Movies')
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
plt.savefig('s3_Top_10_Highest_Grossing_Movies_2.png')
plt.show()

print('#5')
print('=============Average Box Office Collection by Genre============')
#Grouping movies by genre to compute and visualize the average box office revenue
query='''
select 
    imdb_genre as genre,
    round(avg(box_office_collection),2) as avg_revenue
from 
    movies
group by 
    imdb_genre
order by avg_revenue desc
'''

#read the query and store it in a dataframe df
df=pd.read_sql_query(query,conn)
print(df)
'''
            #5
            =============Average Box Office Collection by Genre============
                   Genre   avg_revenue
            0     Sci-Fi  3.511279e+08
            1  Adventure  2.754179e+08
            2     Comedy  1.714915e+08
            3   Thriller  1.546885e+08
            4      Drama  1.088979e+08
            5     Horror  5.414383e+07
            6    unknown  1.050258e+07
'''

plt.figure(figsize=(12,6))
bars=plt.bar(df['genre'],df['avg_revenue'],color='orange')
plt.xticks(rotation=45,ha='right')
plt.ylabel('Average Box Office Collection(USD)')
plt.xlabel('Genre')
plt.title('Average Box Office Collection by Genre')

# 可选优化：设置y轴范围
plt.ylim(0.5e+07, 4e+08)
plt.grid(axis='y', linestyle='--', alpha=0.7)

# 可选优化：在柱子末端显示具体的值
for bar in bars:
    height = bar.get_height()
    # 在柱子上方显示值
    plt.text(bar.get_x(),height + 0.3e+07 ,   #文字显示的位置（x,y坐标）
             f'{height:,}',
             va='bottom', ha='left', fontsize=10)   #让文字底部贴着坐标点。



plt.tight_layout()
plt.savefig('s4_Average_Box_Office_Collection_by_Genre.png')
plt.show()


print('#6')
print('===================Number of Movies Released Per Year=================')
#This plot shows the count of movies released each year.

query='''
select 
    year as year,
    count(movie) as [number of movies]
from 
    movies
group by 
    year
order by
    year
'''
#read the query and store it in a dataframe df
df=pd.read_sql_query(query,conn)
print(df)

'''
                #6
                ===================Number of Movies Released Per Year=================
                    year  number of movies
                0   1919                 1
                1   1921                 2
                2   1923                 1
                3   1924                 2
                4   1925                 3
                ..   ...               ...
                92  2018                49
                93  2019                74
                94  2020                40
                95  2021                18
                96  2022                 1
                
                [97 rows x 2 columns]
'''

plt.figure(figsize=(12,6))
plt.plot(df['year'],df['number of movies'],marker='o',linestyle='-',color='green')
plt.xlabel('Year')
plt.ylabel('Number of Movies')
plt.title('Number of Movies by Year')
#plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.grid(True)
plt.tight_layout()
plt.savefig('s5_Number of Movies by Year.png')
plt.show()

print('#7')
print('=======================Average IMDb Rating by Year======================')
query='''
select
    year,
    round(avg(imdb_rating),2) as average_imdb_rating
from
    movies
group by
    year
order by
    year
'''
#read the query and store it in a dataframe df
df = pd.read_sql_query(query, conn)
print(df)

'''
#7
            =======================Average IMDb Rating by Year======================
                year  average_imdb_rating
            0   1919                 8.00
            1   1921                 7.30
            2   1923                 7.20
            3   1924                 7.30
            4   1925                 7.80
            ..   ...                  ...
            92  2018                 6.91
            93  2019                 6.98
            94  2020                 7.02
            95  2021                 6.93
            96  2022                 6.90
            
            [97 rows x 2 columns]
'''

plt.figure(figsize=(12,6))
plt.plot(df['year'],df['average_imdb_rating'],marker='o',linestyle='-',color='purple')
plt.xlabel('Year')
plt.ylabel('average_imdb_rating')
plt.title('IMDB rating trend by year')
plt.grid(True)
plt.tight_layout()
plt.savefig('s6_IMDB rating trend by year.png')
plt.show()

print('#8')
print('=====================Low-Rated but High-Earning Movies===================')
'''This query explores an interesting contradiction — movies that received poor IMDb ratings (below 6.0) yet managed to earn over $100 million at the box office. These could represent strong marketing, star power, or audience divergence from critics.'''
query='''
select
    movie,
    imdb_rating,
    box_office_collection
from 
    movies
where
    imdb_rating<6 and box_office_collection >100000000
order by
    box_office_collection desc
'''

#read the query and store it in a dataframe df
df = pd.read_sql_query(query, conn)
print(df)

'''
#8
                =====================Low-Rated but High-Earning Movies===================
                                                 movie  imdb_rating  box_office_collection
                0                        Casino Royale          5.0            594420283.0
                1                           Cinderella          4.2            542351353.0
                2                  Clash of the Titans          5.8            493214888.0
                3                            The Mummy          5.4            416385488.0
                4   High School Musical 3: Senior Year          4.8            274392880.0
                5              Lara Croft: Tomb Raider          5.7            273330185.0
                6   Journey to the Center of the Earth          5.8            243180937.0
                7                           The Driver          3.6            243180937.0
                8        The Day the Earth Stood Still          5.5            237370350.0
                9                       Into the Woods          5.9            212550576.0
                10                       The Equalizer          5.0            192903624.0
                11             Jason and the Argonauts          5.9            162122642.0
                12                   A Wrinkle in Time          4.2            133214549.0
                13                            The Omen          5.5            119295584.0
                14           A Nightmare on Elm Street          5.2            117729621.0
                15                               Ouija          4.5            103300632.0
                16                 My Bloody Valentine          5.4            102836002.0
                17                    The Devil Inside          4.2            101759490.0
'''

plt.figure(figsize=(12,6))
bars=plt.barh(df['movie'],df['box_office_collection'],color='orange')
plt.xlabel('box office collection(USD)')
plt.title('low_rated but High_earning Movies')
plt.gca().invert_yaxis()

# 可选优化：设置X轴范围
plt.xlim(0.5e+08, 6e+08) # 或者设置x坐标的起止值
plt.grid(axis='x', linestyle='--', alpha=0.7)
# 可选优化：在柱子末端显示具体的分数
for bar in bars:
    width = bar.get_width()
    # 在柱子右侧显示分数，保留1位小数
    plt.text(width + 0.1e+08 , bar.get_y() + bar.get_height()/2,
             f'{width:,.1f}',
             va='center', ha='left', fontsize=10)



plt.tight_layout
plt.savefig('s7_low_rated but High_earning Movies.png')
plt.show()

print('#9')
print('====================Top Genres by Movie Count===================')
# This query displays the top 10 genres in the dataset based on how many movies fall into each category. It helps understand which genres are most represented in the dataset.
query='''
select 
    count(*) as num_of_movies,
    imdb_genre as genre
from 
    movies
group by
    imdb_genre
order by
    count(*) desc
limit 10
'''

df = pd.read_sql_query(query, conn)
print(df)

'''
            ====================Top Genres by Movie Count===================
               num_of_movies      genre
            0            382     Comedy
            1            343    unknown
            2            323      Drama
            3            140     Horror
            4             71   Thriller
            5             66  Adventure
            6             42     Sci-Fi
'''

plt.figure(figsize=(12,6))
bars=plt.bar(df['genre'],df['num_of_movies'],color='skyblue')
plt.title('Top 10 genres by movie count')
plt.ylabel('number of moives')
plt.xticks(rotation=45)
plt.tight_layout

# 可选优化：设置y轴范围
plt.ylim(30, 420)
plt.grid(axis='y', linestyle='--', alpha=0.7)

# 可选优化：在柱子末端显示具体的值
for bar in bars:
    height = bar.get_height()
    # 在柱子上方显示值
    plt.text(bar.get_x()+bar.get_width()/2,height + 5 ,   #文字显示的位置（x,y坐标）
             f'{height:,}',
             va='bottom', ha='center', fontsize=10)   #让文字底部贴着坐标点。


plt.savefig('s8_Top 10 genre by movie count.png')
plt.show()

















