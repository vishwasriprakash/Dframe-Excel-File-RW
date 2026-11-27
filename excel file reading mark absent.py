# Excel file reading mark absent

import pandas as pd
from openpyxl.styles.builtins import output

data = "D:/Data Analytics/Python/file read and write excel/exam.xlsx"

df = pd.read_excel(data)

# Rename column

# df.rename(columns = {'Mark1' : 'Tamil', 'Mark2' : 'English'},inplace = True)

# Subject columns

subjects = ['Mark1','Mark2','Mark3','Mark4','Mark5']

# Total and Average

df["Total"] = df[subjects].apply(pd.to_numeric, errors = 'coerce').sum(axis=1)
df["Average"] = df[subjects].apply(pd.to_numeric, errors = 'coerce').mean(axis=1)

# Count total absences

total_absent = df[subjects].apply(lambda  column: column.astype(str).str.strip().str.upper().eq('A')).sum().sum()

print("Total number of absent entries: ", total_absent)

# Save

output_file = "D:/Data Analytics/Python/file read and write excel/examoutput.xlsx"
df.to_excel(output_file, index=False)

print(f"Processed dat saved to {output_file}")