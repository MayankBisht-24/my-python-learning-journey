'''
Write a program to open three files 1.txt, 2.txt and 3.txt if any these files are not
present, a message without exiting the program must be printed prompting the same.
'''

import os

base = os.path.dirname(__file__)

with open(os.path.join(base, "2.txt"), "r") as f:
    print(f.read())
    
try:
 with open("1.txt", "r") as f :
     print(f.read())
except Exception as e:  
    print(e)     

try:
 with open("2.txt", "r") as f :
     print(f.read())
except Exception as e:  
    print(e)     

try:
 with open("3.txt", "r") as f :
     print(f.read())
except Exception as e:  
    print(e)     

print("Thank You!")