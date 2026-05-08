class Employee :
    def __init__(self):
        print("Constructor of Employee")
    a = 1

class Programmer (Employee) :
    def __init__(self):
        print("Constructor of Programmer")
    b = 2

class Manager (Programmer):
    def __init__(self):
        super().__init__() # Calls the constructor of the parent class (Programmer)
        print("Constructor of Manager")

    c = 3

# o = Employee()
# print(o.a) # Prints the 'a' attribute
# print(o.b) # Shows an error because 'b' is not defined in the Employee class

# o = Programmer()
# print(o.a , o.b) 

o = Manager()
print(o.a , o.b , o.c)

