import json
import random
def login():
    menu = """
           -----------------------
           | 1 - LOGIN AS USER   |
           | 2 - LOGIN AS ADMIN  |
           -----------------------"""
    print(menu)
    access = True
    while access:
        try :
            user = int(input("Enter your choice :"))
            access = False
        except:
            print("Enter numbers only")
    if user == 1:
        user = 'user'   
    elif user == 2:
        user = 'admin'
    else:
        user = False
    return user

def admin_login():
    user_name = "admin"
    pas = 'admin@123'
    
    enter_username = input("Enter username :").lower()
    enter_pass = input("Enter password :").lower()

    login_access = False

    if enter_username == user_name and enter_pass == pas:
        login_access = True
    if enter_username != user_name:
        print("Invalid username")
    else:
        print("Invalid Password")
    
    return login_access

def user_name(name):
    
    try:
        with open("user_info.json","r") as f:
            user = json.load(f)
    except:
        user =[]
    username = name + str(random.randint(1,999))
    for u in user:
        while u["username"] == username:
            username = name + str(random.randint(1,999))

    return username,user

def user_register():
    user = {}
    
    name = input("Enter your Name :").lower()
    address = input("Enter your address :").lower()
    phone = int(input("Enter your contact no :"))
    password = input("Select Strong Password :").lower()
    cnf_pass = input("Confirm Your Passworr :").lower()
    history = []
    username , users = user_name(name)

    if password == cnf_pass:
        print("Your Username :",username)

        user["Name"] = name
        user["address"] = address
        user["phone"] = phone
        user["username"] = username
        user["password"] = password
        user["history"] = history

        users.append(user)
        with open("user_info.json","w") as f:
            json.dump(users,f,indent=4) 
        print("Ragistration sucessful")
    else:
        print("both password did not match")

def user_login():
    login_access = False
    choice = input("do you alrady have account (yes/no) :").lower()
    
    if choice == 'y' or choice == 'yes':
        u_name =  input("Enter your username :")
        pas =  input("Enter your password :")
        login_access = True
        with open("user_info.json",'r') as f:
            user = json.load(f)
        
        for u in user:
            if u['username'] == u_name:
                if u['password'] == pas:
                    login_access = True
                else:
                    print("Password invalid!!")
            else:
                print("Username invalid!!")
    else:
        user_register()
    return login_access,u_name,pas