'''
Write a program to mine a log file and find out whether it contains 'python'.
 '''

with open("log.txt" , encoding="utf-8") as f :
    content = f.read()

    if("python" in content.lower()) :
        print("Yes python Is Present") 
    else :
        print("No python Is Not Present")