# importing libraries
from operator import truediv

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#Analyzing the dataset - 'tmdb_5000_movies.csv'
#Load the csv file

print('#1========了解文件信息及数据结构等=========')
df=pd.read_csv('tmdb_5000_movies.csv')
#We print the first five records of df using the df.head() function
print(df.head())

with pd.option_context('display.max_columns', None):   #显示全部列
    print(df.head())

print('\n\nInformation of the dataset:\n')
print(df.info())
'''

'''

print('#2')
#core data cleaning steps
print("-------------------------------Core cleaning steps-----------------------------------")
# Checking for missing values
print("-------------------------------Checking for missing values-----------------------------------")
print(df.isnull().sum())

print("-------------------------------Checking num of duplicate rows -------------------------")
print(df.duplicated().sum())

print("-------------------------------Column names -------------------------------")
for col in df.columns:
    print(col)

print("-----------------------------Viewing data types of all columns-----------------------------")
print(df.dtypes)

print('#3')
print("----------------------------------Count null values in each row--------------------------------")
null_counts=df.isnull().sum(axis=1) #每一行空值数
print(type(null_counts))
#print(null_counts) #列出行号和对应的空值数
print("--------------------print max_null_count in a row---------------------")
max_null_count = null_counts.max()
print("Maximum num of nulls in a row: ",max_null_count)
print(null_counts.idxmax())        # 缺失值最多的行标签(若有多个，选第一个）
print(df.loc[null_counts.idxmax()])  # 查看该行内容
print(df.loc[4140])

print("------------------Num of the rows containing maximum nulls------------------------")
rows_with_max_nulls=df[null_counts==max_null_count]  #所有缺失值=最大缺失值 的行
print(rows_with_max_nulls)

row_count=len(rows_with_max_nulls)
print("Number of rows with maximum", max_null_count,"rows of  null values:" ,row_count)

print('#4')
print("----------------------------------------Work on homepage column---------------------------------------------------")
#check how many missing values
print('homepage column missing values in total:',df['homepage'].isnull().sum())
#fill the null with 'unknown' keyword
df.fillna({'homepage':'unknown'}, inplace=True)
#count how many rows contain 'unknown' for homepage column
count=(df['homepage']=='unknown').sum()
print('\nTotal num of rows where homepage is \'unknown\': ', count)

#check how many missing values after filling
print('homepage column missing values in total after filling: ', df['homepage'].isnull().sum())


print('#5')
print("----------------------------------------Work on overview column---------------------------------------------------")
#check how many missing values
print('overview column missing values in total:',df['overview'].isnull().sum())
#fill the null with 'unknown' keyword
df.fillna({'overview':'unknown'}, inplace=True)
#count how many rows contain 'unknown' for overview column
count=(df['overview']=='unknown').sum()
print('\nTotal num of rows where overview is \'unknown\': ', count)

#check how many missing values after filling
print('overview column missing values in total after filling: ', df['overview'].isnull().sum())


print('#6')
print("----------------------------------------Work on tagline column---------------------------------------------------")
#check how many missing values
print('tagline column missing values in total:',df['tagline'].isnull().sum())
#fill the null with 'unknown' keyword
df.fillna({'tagline':'unknown'}, inplace=True)
#count how many rows contain 'unknown' for overview column
count=(df['tagline']=='unknown').sum()
print('\nTotal num of rows where tagline is \'unknown\': ', count)

#check how many missing values after filling
print('tagline column missing values in total after filling: ', df['tagline'].isnull().sum())




print('#7')
print("----------------------------------------Work on runtime column---------------------------------------------------")
#check how many missing values
print('runtime column missing values in total:',df['runtime'].isnull().sum())
med=df['runtime'].median()
count=(df['runtime']==med).sum()
print('count of median',med,count)
df['runtime'] = df['runtime'].fillna(df['runtime'].median())
count1=(df['runtime']==med).sum()
print('count of median',med,count1)

#check how many missing values after filling with median
print('runtime column missing values in total after filling: ', df['runtime'].isnull().sum())

print('#8')
print("----------------------------------------Work on release_date column---------------------------------------------------")
#check how many missing values
print('release_date column missing values in total:',df['release_date'].isnull().sum())
numb=df[df['release_date'].isnull()].index
with pd.option_context('display.max_columns', None):   #显示全部列
     print(df.iloc[numb])
print("\n--------------------drop the rows of release_date column with null values from the actual dataframe---------------------")
df.dropna(subset=['release_date'], inplace=True)
print(df.head())
print(df.tail())
print('num of rows now:',len(df))
print(df.iloc[4553])
#check how many missing values after dropping
print('release_date column missing values in total after dropping: ', df['release_date'].isnull().sum())

print('#9==========索引连续重排==========')
df.reset_index(drop=True, inplace=True) #索引连续重排,删掉了4553，索引号由0-4802到0-4801.
print(df.head())
print(df.tail())
print('\n\nInformation of the dataset:\n')
print(df.info())

print('#9')
print("----------------------------------------Work on budget column---------------------------------------------------")

count=(df['budget']==0).sum()
print('0 budget:',count)
# check the summary of statistics
print('summary of statistics: ', df['budget'].describe(), sep='\n')

sns.histplot(df['budget'], bins=20, kde=True)
plt.title('Distribution of budget')
plt.xlabel('tmdb_budget')
plt.ylabel('Count')
plt.savefig('pp1_Distribution of tmdb_budget.png')
plt.show()
print("----------------------------------------Work on budget column(delete zero value)---------------------------------------------------")
budget_nonzero = df[df['budget'] > 0]          # 或 df['budget'] != 0
print('0 budget count:', (df['budget'] == 0).sum())
print('nonzero rows:', len(budget_nonzero))
print(budget_nonzero['budget'].describe())

sns.histplot(budget_nonzero['budget'], bins=20, kde=True)
plt.title('Distribution of budget (excluding 0)')
plt.xlabel('tmdb_budget')
plt.ylabel('Count')
plt.savefig('pp2_Distribution of tmdb_budget_nonzero.png')
plt.show()


print('#10')
print("----------------------------------------Work on revenue column---------------------------------------------------")

count=(df['revenue']==0).sum()
print('0 revenue:',count)
# check the summary of statistics
print('summary of statistics: ', df['revenue'].describe(), sep='\n')

sns.histplot(df['revenue'], bins=20, kde=True)
plt.title('Distribution of revenue')
plt.xlabel('tmdb_revenue')
plt.ylabel('Count')
plt.savefig('pp3_Distribution of tmdb_revenue.png')
plt.show()
print("----------------------------------------Work on revenue column(delete zero value)---------------------------------------------------")
revenue_nonzero = df[df['revenue'] > 0]          # 或 df['revenue'] != 0
print('0 revenue count:', (df['revenue'] == 0).sum())
print('nonzero rows:', len(revenue_nonzero))
print(revenue_nonzero['revenue'].describe())

sns.histplot(revenue_nonzero['revenue'], bins=20, kde=True)
plt.title('Distribution of revenue (excluding 0)')
plt.xlabel('tmdb_revenue')
plt.ylabel('Count')
plt.savefig('pp4_Distribution of tmdb_revenue_nonzero.png')
plt.show()

print('#11')
print("----------------------------------------Work on runtime column---------------------------------------------------")

count=(df['runtime']==0).sum()
print('0 runtime:',count)
# check the summary of statistics
print('summary of statistics: ', df['runtime'].describe(), sep='\n')

sns.histplot(df['runtime'], bins=20, kde=True)
plt.title('Distribution of runtime')
plt.xlabel('tmdb_runtime')
plt.ylabel('Count')
plt.savefig('pp5_Distribution of tmdb_runtime.png')
plt.show()

print("----------------------------------------Work on runtime column(delete zero value)---------------------------------------------------")
runtime_nonzero = df[df['runtime'] > 0]          # 或 df['runtime'] != 0
print('0 runtime count:', (df['runtime'] == 0).sum())
print('nonzero rows:', len(runtime_nonzero))
print(runtime_nonzero['runtime'].describe())

sns.histplot(runtime_nonzero['runtime'], bins=20, kde=True)
plt.title('Distribution of runtime (excluding 0)')
plt.xlabel('tmdb_runtime')
plt.ylabel('Count')
plt.savefig('pp6_Distribution of tmdb_runtime_nonzero.png')
plt.show()

print('#12')
print("----------------------------------------Work on vote_average column---------------------------------------------------")

count=(df['vote_average']==0).sum()
print('0 vote_average:',count)
# check the summary of statistics
print('summary of statistics: ', df['vote_average'].describe(), sep='\n')

sns.histplot(df['vote_average'], bins=20, kde=True)
plt.title('Distribution of vote_average')
plt.xlabel('tmdb_vote_average')
plt.ylabel('Count')
plt.savefig('pp7_Distribution of tmdb_vote_average.png')
plt.show()

print("----------------------------------------Work on vote_average column(delete zero value)---------------------------------------------------")
vote_average_nonzero = df[df['vote_average'] > 0]          # 或 df['vote_average'] != 0
print('0 vote_average count:', (df['vote_average'] == 0).sum())
print('nonzero rows:', len(vote_average_nonzero))
print(vote_average_nonzero['vote_average'].describe())

sns.histplot(runtime_nonzero['vote_average'], bins=20, kde=True)
plt.title('Distribution of vote_average (excluding 0)')
plt.xlabel('tmdb_vote_average')
plt.ylabel('Count')
plt.savefig('pp8_Distribution of tmdb_vote_average_nonzero.png')
plt.show()


print('#13')
print('==================save the cleaned data into a csv file================')
#save the cleaned data into a csv file
df.to_csv('tmdb_movies_cleaned.csv',index=False)
#find the saved location of csv
#import os
#print(os.getcwd())

# Load it back
df_cleaned=pd.read_csv('tmdb_movies_cleaned.csv')
print(df_cleaned.info())
print(df_cleaned.head())
print(df_cleaned.tail())


print('#14')
print('==================save the cleaned data with nonzero for budget&revenue into a csv file================')
df1=budget_nonzero
df2=df1[df1['revenue']>0]  #nonzero for budget&revenue
#save the cleaned data into a csv file
df2.to_csv('tmdb_movies_cleaned_nonzero.csv',index=False)
#find the saved location of csv
#import os
#print(os.getcwd())

# Load it back
df_cleaned_nonzero=pd.read_csv('tmdb_movies_cleaned_nonzero.csv')
print(df_cleaned_nonzero.info())
print(df_cleaned_nonzero.head())
print(df_cleaned_nonzero.tail())