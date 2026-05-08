'''
Write a program to find out the line number where python is preesent in ques 6. 
'''

with open("log.txt" , encoding="utf-8") as f :
    lines = f.readlines()

lineno = 1
for line in lines :
    if("python" in line.lower()) :
        print(f"Yes python is present. Line no : {lineno} ")
        break
    lineno += 1

else :
    print("No python is not present")