# f = open("file.txt", "r")
# data = f.read()
# print(data)
# f.close()  

import os

base = os.path.dirname(__file__)
path = os.path.join(base, "file.txt")

with open(path, "r") as f:
    print(f.read())