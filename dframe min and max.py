import pandas as pd

data = {
    'Regno' : [101,102,103,104],
    'Name' : ['Arun','Bala','Cathy','David'],
    'Mark1' : [80,65,90,55],
    'Mark2' : [75,70,85,60],
    'Mark3' : [90,60,88,50],
    'Mark4' : [85,72,92,65],
    'Mark5' : [70,68,80,58]
}

#df = pd.DataFrame(data, columns = ['Regno','Name','Mark1','Mark2','Mark3','Mark4','Mark5'])

df = pd.DataFrame(data)

subjects = ['Mark1','Mark2','Mark3','Mark4','Mark5']

# Row-wise calculations

df['Total'] = df[subjects].sum(axis=1)
df['Average'] = df[subjects].mean(axis=1)
df['Minimum'] = df[subjects].min(axis=1)
df['Maximum'] = df[subjects].max(axis=1)
df['Count'] = df[subjects].count(axis=1)

print(df)