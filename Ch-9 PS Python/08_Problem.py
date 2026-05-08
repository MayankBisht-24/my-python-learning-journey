'''
Write a program to make a copy of a text file "this.txt".
'''

import os

print("Current Folder:", os.getcwd())

with open("this.txt", encoding="utf-8") as f:
    content = f.read()

print("Content Found:", content)

with open("this_copy.txt", "w", encoding="utf-8") as f:
    f.write(content)

print("Copy Completed")
