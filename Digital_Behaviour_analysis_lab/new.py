import pandas as pd
df = pd.read_csv('digital_behaviour.csv')
print("The first five rows: {df.head()}")
print("The first five rows: {df.tail()}")
print("The dimentions of the data frame is: {df.shape}")
print("column names of the dataframe is: {list(df.columns)}")
print("{df[['insta_minutes','video']].describe()}")

#total insta time across all days
col=df['insta_time']
print("col.sum()")

#avg study time
avg=df['study_time'].mean()
print({round(avg,2)})

#highest yt day
highest=df['yt_time'].max()
print({highest})

#days where insta was above 100 min
print(df[df['insta_minutes']>100])

# days where study time was above 180 min
print(df[df['study_time']>180])

#the days where insta was less and study was high
df[df['study_min']<df['insta_min']]

#dorting in decending
top_insta = df.sort_values("insta_min",ascending=false).head(10)

df['Total_Screen_Time']=(df['insta_minutes']+df['study_minutes']+df['youtube_minutes'])

df[screen_hours]=(df['Total_Screen_Time']/60).round(2)


