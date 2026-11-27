import pandas as pd

data = {
    'Regno' : [101,102,103],
    'Name' : ['Arun','Bala','Cathy'],
    'Mark1' : [80,'A',90],
    'Mark2' : [75,70,'A'],
    'Mark3' : [90,60,88],
    'Mark4' : ['A',72,92],
    'Mark5' : [70,68,80]
}

#df = pd.DataFrame(data, columns = ['Regno','Name','Mark1','Mark2','Mark3','Mark4','Mark5'])

df = pd.DataFrame(data)

subjects = ['Mark1','Mark2','Mark3','Mark4','Mark5']

# Convert A to NaN (Not a Number) for Calculations

Marks = df[subjects].replace('A',pd.NA)

# Convert remaining Values to Numbers

Marks = Marks.apply(pd.to_numeric, errors = 'coerce')

df['Total'] = Marks.sum(axis=1)
df['Average'] = Marks.mean(axis=1)
df['Minimum'] = Marks.min(axis=1)
df['Maximum'] = Marks.max(axis=1)

# Count Number of Absent Subjects

df['Absent_Count'] = df[subjects].eq('A').sum(axis=1)
#df['Absent_Count_Mean'] = df[subjects].eq('A').mean(axis=1)
#df['Absent_Count_Minimum'] = df[subjects].eq('A').min(axis=1)
#df['Absent_Count_Maximum'] = df[subjects].eq('A').max(axis=1)

# Count Number of Subject with Marks

df['Mark_Count'] = Marks.count(axis=1)

print(df)

