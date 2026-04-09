import random
import time



print(chr(random.randint(58,64)))# symbol part 2


def random_password(length): 
    char_type=["upper","lower","digit","symbol"]
    valid_pass=False
    while not valid_pass:
        has_upper=False
        has_lower=False
        has_digit=False
        has_symbol=False
        
        password=""
        for i in range(length):
            character=random.choice(char_type)
            if character == "upper":
                password+=(chr(random.randint(65,90)))# UPPERCASE LETTERS
            elif character == "lower":
                password+=(chr(random.randint(97,122)))# lowercase letters
            elif character == "digit":
                password+=(chr(random.randint(48,57)))# digit
            else:
                random_symbol=random.randint(1,2)
                if random_symbol==1:
                    password+=(chr(random.randint(33,47)))# symbol part 1
                else:
                    password+=(chr(random.randint(58,64)))# symbol part 2
            
        if len(password)>=4:
            for char in password:
                if char.isupper():
                    has_upper=True
                if char.islower():
                    has_lower=True
                if char.isdigit():
                    has_digit=True
                if not char.isalnum():
                    has_symbol=True
            if has_upper and has_lower and has_digit and has_symbol:
                valid_pass = True
                break

    return password

def create_user(user_db):
    username=input("Create An Account:")
    password=random_password(12)
    print(f"{username}'s Password: {password}\n")
    user_db[username]=password
    return user_db


def login(user_db):
    global login_status
    check_username=input("Enter your Username:")
    if check_username in user_db:
        check_password=input("Enter your Password:")
        real_password=user_db[check_username]
        if real_password==check_password:
            print("Login successful!\n")
            login_status=True
        else:
            print("Your Password is incorrect")
    else:
        print("Your Username does not exist")
    return login_status

def check_account(user_db):
    for username,password in user_db.items():
        print(f"{username}: {password}\n")

def menu():
    print("Username And Password Manager")
    print("-----------------------------")
    print("1.Create a New Account")
    print("2.Login")
    print("3.View All Accounts")
    print("4.Exit Program\n")
    while True:
        user_choice=input("Enter 1,2,3 or 4\n")
        if user_choice=="4":
            print("Bye Bye")
            break
        elif user_choice=="3":
            check_account(user_db)
        elif user_choice=="2":
            login(user_db)
        elif user_choice=="1":
            create_user(user_db)
        else:
            print("1,2,3 or 4\n")


user_db={}
login_status=False

menu()
