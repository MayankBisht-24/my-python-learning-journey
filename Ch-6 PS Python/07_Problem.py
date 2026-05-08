# Write a program to find out whether a given post is taking about "Mayank" or not.


post = input("Enter The Post : ")

if("Mayank".lower() in post.lower()) :
    print("This post is talking about Mayank")
else :
    print("This post is not talking about Mayank")
