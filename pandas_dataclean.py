# importing libraries

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#Analyzing the dataset - 'BoxOfficeCollections.csv'
#Load the csv file

df=pd.read_csv('BoxOfficeCollections.csv')
#We print the first five records of df using the df.head() function
print(df.head())

print('\n\nInformation of the dataset:\n')
print(df.info())

'''            
                              Movie  Year  Score  ...  metascore time_minute     Votes
            0               Hot Rod  2007     39  ...       43.0        88.0   84956.0
            1            Game Night  2018     85  ...       66.0       100.0  229292.0
            2  The First Wives Club  1996     49  ...       58.0       103.0   48413.0
            3           Scary Movie  2000     52  ...       48.0        88.0  254927.0
            4              Blockers  2018     84  ...       69.0       102.0   78498.0
            
            [5 rows x 13 columns]
            
            
            Information of the dataset:
            
            <class 'pandas.DataFrame'>
            RangeIndex: 1378 entries, 0 to 1377
            Data columns (total 13 columns):
             #   Column                 Non-Null Count  Dtype  
            ---  ------                 --------------  -----  
             0   Movie                  1378 non-null   str    
             1   Year                   1378 non-null   int64  
             2   Score                  1378 non-null   int64  
             3   Adjusted Score         1378 non-null   float64
             4   Director               1377 non-null   str    
             5   Cast                   1356 non-null   str    
             6   Consensus              1378 non-null   str    
             7   Box Office Collection  962 non-null    float64
             8   Imdb_genre             1024 non-null   str    
             9   IMDB Rating            1015 non-null   float64
             10  metascore              926 non-null    float64
             11  time_minute            1016 non-null   float64
             12  Votes                  1015 non-null   float64
            dtypes: float64(6), int64(2), str(5)
            memory usage: 140.1 KB
            None
'''





