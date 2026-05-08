"""Write a program to fill in a letter template given below with name date. """
# letter = '''
    #    Dear <|Name|> ,
    #    You are selected!
    #    <|Date|> 
    #    ''''
letter = '''Dear <|Name|>, 
You are selected!
<|Date|> '''
         
print(letter.replace("<|Name|", "Mayank").replace("<|Date|>", "24 October 2026"))