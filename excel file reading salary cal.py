# CSV file salary calculation

import pandas as pd

data = "D:/Data Analytics/Python/file read and write excel/salaryqn.xlsx"

df = pd.read_excel(data)

#print(df)

salary = df['BS']

df['DA'] = salary * (15/100)

df['TA'] = salary * (5/100)

df['HRA'] = salary * (20/100)

df['NS'] = salary + df['DA'] + df['TA'] + df['HRA']

df['PF'] = salary * (10/100)

df['GS'] = df['NS'] - df['PF']

output_file = "D:/Data Analytics/Python/file read and write excel/salaryop.xlsx"

df.to_excel(output_file, index=False)

print(f"Processed data to be saved to {output_file}")



