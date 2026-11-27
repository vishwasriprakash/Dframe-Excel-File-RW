import re

with open("D:/Data Analytics/Python/filereadingandwriting/fr.txt",'r+') as f:
    content = f.readlines()

res = []

for data in content:
    res.extend(re.findall(r'#(\w+)', data))
print(res)

listToStr = ' '.join([str(elem) for elem in res])
print(listToStr)

file1 = open("D:/Data Analytics/Python/filereadingandwriting/fw.txt","w")
file1.writelines(listToStr)
file1.close()

