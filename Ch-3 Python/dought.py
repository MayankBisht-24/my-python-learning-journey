# subject = {
#    "math" : 80 , 
#    "science" : 75 , 
#     "english" : 90

# }
# total_marks = sum(subject.values())
# print(total_marks)
# average_marks = total_marks / len(subject)
# print(average_marks)

# student = {
#     "name" : "Mayank" ,
#     "age" : 20 ,
#     "city" : "haridwar" ,
# }
# updated_student = student.copy()
# updated_student["city"] = "delhi"
# print(student)
# print(updated_student)

# fruits = {
#     "apple" : 120 ,
#     "banana" : 40 ,
#     "mango" : 100
# }

# fruits.keys() # to get all the keys of the dictionary
# fruits.values() # to get all the values of the dictionary   
# fruits.items() # to get all the key value pairs of the dictionary as a list of tuples
# print(fruits.keys())
# print(fruits.values())              
# print(fruits.items())   


# fruits = {
#     "apple" : 120 ,
#     "grapes" : 40 ,
#     "mango" : 100
# }

# if "banana" in fruits :
#     print("banana is available")
# else :
#     print("banana is not available")


# fruits = {
#     "apple" : 120 ,
#     "grapes" : 40 ,
#     "mango" : 100
# }
# fruits.update({"orange": 60})
# print(fruits)


# If Elif Else Statement Qestion

# marks = int(input("Enter Your Marks :"))

# if marks >= 90 :
#     print("Grade A")

# elif marks >= 75 :
#     print("Grade B")

# elif marks >= 50 :
#     print("Grade C")

# else :
#     print("Fail")


try:
    balance = int(input("Enter Your Balance : "))
    withdrawal = int(input("Enter Withdrawal Amount : "))

    if withdrawal <= 0:
        print("Invalid Withdrawal Amount")
    elif withdrawal > balance:
        print("Insufficient Balance")
    else:
        balance -= withdrawal
        print("Transaction Successful")
        print("Remaining Balance :", balance)
except ValueError:
    print("Please enter valid numbers only.")

try:
    balance = int(input("Enter Your Balance : "))
    withdrawal = int(input("Enter Withdrawal Amount : "))

    if withdrawal <= 0:
        print("Invalid Withdrawal Amount")
    elif withdrawal > balance:
        print("Insufficient Balance")
    else:
        balance -= withdrawal
        print("Transaction Successful")
        print("Remaining Balance :", balance)
except ValueError:
    print("Please enter valid numbers only.")
