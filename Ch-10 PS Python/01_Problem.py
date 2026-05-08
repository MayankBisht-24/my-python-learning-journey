'''
Create a class “Programmer” for storing information of few programmers
working at Microsoft.
'''

class Programmer :
    company = "Microsoft"
    def __init__(self , name , salary , pincode) :
        self.name = name
        self.salary = salary
        self.pincode = pincode


p = Programmer("Mayank" , 1400000 , 249402)
print(p.name , p.salary , p.pincode , p.company)        
r = Programmer("Rohan" , 1400000 , 249402)
print(r.name , r.salary , r.pincode , r.company)        