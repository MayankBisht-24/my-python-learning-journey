# st = "Who the fuck you are?"

# f = open("myfile.txt" ,"w")

# f.write(st)

# f.close() 

with open("newfile.txt", "x") as f:
    f.write("Who the fuck you are?")