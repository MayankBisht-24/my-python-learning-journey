name = int(input("Enter your age: "))

match name:
    case 0:
        print("you are a baby")
    case 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9:
        print("you are a child")
    case 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18:
        print("you are a teenager") 
    case 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29:
        print("you are a young adult")
    case 30 | 31 | 32 | 33 | 34 | 35:
        print("you are an adult")
    case _:
        print("you are old")
