'''
Can you change the self-parameter inside a class to something else (say
“mayank”). Try changing self to “slf” or “mayank” and see the effects.
'''

from random import randint

class Train :

    def __init__(slf , trainNo) :
        slf.trainNo = trainNo

    def book(mayank , fro , to) :
        print(f"Ticket is booked in train no: {mayank.trainNo} from {fro} to {to}")

    def getStatus(self) :
        print(f"Train no: {self.trainNo} is running on time")

    def getFare(self , fro , to) :
        print(f"Train fare in train no: {self.trainNo} from {fro} to {to}  is {randint(444 , 6969)}")

t = Train(148841)
t.book("Haridwar" , "Nanital")
t.getStatus()
t.getFare("Haridwar" , "Nanital")        