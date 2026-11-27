import re
import time

with open("D:\\Data Analytics\\Python\\filereadingandwriting\\vish.txt",'r+') as f:  # use \\ or /
    content = f.readlines()

res = []

for data in content:
    res.extend(re.findall(r'#(\w+)', data))
print(res)

listToStr = ' '.join([str(elem) for elem in res])
print(listToStr)

file1 = open("D:\\Data Analytics\\Python\\filereadingandwriting\\output.txt","w")   # use \\ or /
file1.writelines(listToStr)
file1.close()