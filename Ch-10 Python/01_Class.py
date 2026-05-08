class Employee :
    language = "Py" # This is a class attribute
    salary = 1200000


mayank = Employee()
mayank.name = "Mayank" # This is instance attribute
print(mayank.name , mayank.language , mayank.salary)

rohan = Employee()
rohan.name = "Rohan Roro Robinson"
print(rohan.name , rohan.salary , rohan.language)

# Here name us instance attribute and salary and language are class attributes as they directely belong to the class. 