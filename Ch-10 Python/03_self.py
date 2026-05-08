class Employee :
    language = "Python" # This is a class attribute
    salary = 1200000
    def getInfo(self) :
     print(f"The language is {self.language}. The salary is {self.salary}")
    @staticmethod
    def greet() :
     print("Good Morning")
    

mayank = Employee()
# mayank.language = "JavaScript" # This is instance attribute
mayank.greet()
mayank.getInfo()
# Employee.getInfo(mayank)



