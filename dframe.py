import pandas as pd

Name = ['tom','krish','arun','juli']
Marks = [95,63,54,47]

list_tuples = list(zip(Name,Marks))
print(list_tuples)
print()

dframe = pd.DataFrame(list_tuples, columns = ['Name','Marks'])
print(dframe)