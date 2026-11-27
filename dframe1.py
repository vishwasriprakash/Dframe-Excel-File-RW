import pandas as pd

course = ['Java','Python','C','C++','JavaScript','Swift','Go']

dframe = pd.DataFrame(course, columns = ['Course'])

print(dframe)
print()

import pandas as pd

data = {
    'Name' : ['Tom','Joseph','Krish','John'],
    'Age' : [20,21,19,18]
}

df = pd.DataFrame(data, columns = ['Name','Age'])
print(df)