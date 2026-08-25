def check_password():
    while True:
        password = input ( "Enter your password: " ) 

        if password == "quit": break 

        has_number = any(char.isdigit () for char in password)
        has_uppercase = any(char.isupper () for char in password)
        has_lowercase = any(char.islower () for char in password)
        has_symbol = any(not char.isalnum () for char in password)

        if len(password) < 8:
            print("password failed: Less than 8 characters")
        elif has_number and has_uppercase and has_lowercase and has_symbol:
            print("password strength: Strong")
        elif has_number and has_uppercase and has_lowercase:
            print("password strength: Medium")    
        else:
            print("password strength: Weak")   

check_password()                  