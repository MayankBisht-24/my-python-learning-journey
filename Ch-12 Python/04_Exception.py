try :
    a = int(input("Enter a number : "))
    print(a)

except ValueError as e:
    print("Invalid input, please enter a number.")
    print(e)

print("Thank yoou for using the program.")