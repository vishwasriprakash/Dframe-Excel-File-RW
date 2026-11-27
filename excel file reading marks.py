# Using CSV File

import pandas as pd

data = pd.read_csv("D:/Data Analytics/Python/file read and write excel/MarksQn.csv")

# for Excel file
#data = pd.read_excel("D:/Data Analytics/Python/file read and write excel/MarksQn1.xlsx")

df = pd.DataFrame(data)

subjects = ['Mark1','Mark2','Mark3','Mark4','Mark5']

df['Total'] = df[subjects].sum(axis=1)
df['Average'] = df[subjects].mean(axis=1)
df['Minimum'] = df[subjects].min(axis=1)
df['Maximum'] = df[subjects].max(axis=1)
df['Count'] = df[subjects].count(axis=1)

print(df)
