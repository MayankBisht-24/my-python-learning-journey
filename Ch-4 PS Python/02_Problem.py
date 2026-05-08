# Write a program to accept marks of 6 students and display them in a sorte manner.

# Write a program to store seven marks in a list entered by the user.

marks = []

f1 = int(input("Enter Marks Here : "))
marks.append(f1)
f2 = int(input("Enter Marks Here : "))
marks.append(f2)
f3 = int(input("Enter Marks Here : "))
marks.append(f3)
f4 = int(input("Enter Marks Here : "))
marks.append(f4)
f5 = int(input("Enter Marks Here : "))
marks.append(f5)
f6 = int(input("Enter Marks Here : "))
marks.append(f6)

marks.sort()
print(marks)