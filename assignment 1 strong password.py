import re
while True:
    password= input("Enter your password: ")
    if len(password) < 8:
        print("Password should include uppercase, lowercase and numbers")
    elif (re.search("[A-Z]",password) and 
          re.search("[a-z]",password) and 
          re.search("[0-9]",password)):
            print("Password is strong")
            break
    else:
        print("Password is weak")
       
