class Employee :
    company = "Netflix"
    def show(self) :
        print(f"The name is {self.name} and the salary is {self.salary}")


# class Programmer :
#     company = "YouTube"
#     def show(self) :
#         print(f"The name is {self.name} and the salary is {self.salary}")

#     def showLanguage(self) :
#         print(f"The name is {self.name} and he is good with {self.language} language")

class Programmer(Employee):
    company = "YouTube"

    def showLanguage(self):
        print(f"The name is {self.name} and he is good with {self.language} language")


a = Employee()
b = Programmer()

print(a.company , b.company)

    