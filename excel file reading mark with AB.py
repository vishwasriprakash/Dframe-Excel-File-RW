# 1st method

# Using Excel file

import pandas as pd

data = pd.read_excel("D:/Data Analytics/Python/file read and write excel/exam.xlsx")

# for csv file

#data = pd.read_csv("D:/Data Analytics/Python/file read and write excel/exam1.csv")

df = pd.DataFrame(data)

subjects = ['Mark1','Mark2','Mark3','Mark4','Mark5']

# Convert A to NaN (Not a Number) for Calculations

Marks = df[subjects].replace('A',pd.NA)

# Convert remaining Values to Numbers

Marks = Marks.apply(pd.to_numeric, errors='coerce')

df['Total'] = Marks.sum(axis=1)
df['Average'] = Marks.mean(axis=1)
df['Minimum'] = Marks.min(axis=1)
df['Maximum'] = Marks.max(axis=1)

# Count Number of Absent Subjects

df['Absent_Count'] = df[subjects].eq('A').sum(axis=1)

# Count Number of Subject with Marks

# df['Marks_Count'] = df[subjects].count(axis=1) # wrong

df['Marks_Count'] = df[subjects].apply(pd.to_numeric, errors = 'coerce').count(axis=1)

print(df)
