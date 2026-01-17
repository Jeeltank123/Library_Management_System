import json
import datetime
from tabulate import tabulate
menu ="""
      +------------------+
      |  1) View Profile |
      |  2) Edit Profile |
      |  3) View books   |
      |  4) Search book  |
      |  5) Request book |
      |  6) View history |
      |  7) Exit         |
      +------------------+
"""
def user_task():
    print(menu)
    access = True
    while access:
        try:
            choice = int(input("Enter what do you want to perform:"))
            access = False
        except:
            print("Numbers only")
    return choice
def user():
    try:
        with open("user_info.json","r") as f:
            users = json.load(f)
    except:
        users =[]
    return users

def books():
    try:
        with open("books.json","r") as f:
            books = json.load(f)
    except:
        books =[]
    return books
    
def change_pass(uname,passw):
    users = list(user())
    for u in users:
        if u['username'] == uname and u['password'] == passw:
            old_pass = input("Enter your old password :").lower()
            if u['password'] == old_pass:
                new_pass = input("Enter New Password :").lower()
                cin_pass = input("Enter New Password :").lower()
                if new_pass == cin_pass:
                    u['password'] = new_pass
                    with open("user_info.json","w") as f:
                        json.dump(users,f,indent=4)
                else:
                    print("Password did't match!")
            else:
                print("Invalid Password !!")

def change_profile(uname,passw,field):
    users = list(user())
    for u in users:
        if u['username'] == uname and u['password'] == passw:
            if field == "phone":
                new_value = int(input("Enter your contect no:"))
            else:
                new_value = input("Enter your name:").lower()
            confirm = input("Enter your password:").lower()
            if u['password'] == confirm:
                    u[field] = new_value
                    with open("user_info.json","w") as f:
                        json.dump(users,f,indent=4)
                    print(f"{field} updated successfully!")
            else:
                print("wrong password:")

#========================================================================================================================

def view_profile(uname,passw):
    users= list(user())
    for u in users:
        if u['username'] == uname and u['password'] == passw:
            print("\n|-------> YOUR PROFILE <-------")
            print(f"| Name       : {u['Name']}")
            print(f"| Address    : {u['address']}")
            print(f"| Mobile No. : {u['phone']}")
            print(f"| Username   : {u['username']}")
            print(f"| Password   : {u['password']}")
            print("|------------------------------\n")

def edit_profile(uname,passw):
    menu = """
            |-----------------------------|
            |     PROFILE SETTINGS        |
            |-----------------------------|
            | 1) Change Name              |
            | 2) Change Address           |
            | 3) Change Contact No.       |
            | 4) Change Password          |
            | 5) Exit                     |
            |-----------------------------|
             """
    access = True
    while access :
        print(menu)
        choice = int(input("Enter what do you want to change:"))
        if choice == 1:
            field = 'Name'
            change_profile(uname,passw,field)
        elif choice == 2:
            field = 'address'
            change_profile(uname,passw,field)
        elif choice == 3:
            field = 'phone'
            change_profile(uname,passw,field)
        elif choice == 4:
            change_pass(uname,passw)
        else:
            access = False

def search_book():
    book_list = books()
    search = input("Enter book name or author name :")
    search_list = []
    book_found = False

    for b in book_list:
        if b['book_name'] == search or b['book_author'] == search:
            search_list.append(b)
            book_found = True
    
    if book_found:
        print(tabulate(search_list,headers="keys",tablefmt="fancy_grid"))
    else:
        print("Book not found")

def book_request(uname,passw):
    users = user()
    book_list = books()
    bookID = int(input("Enter Book id :"))
    date = datetime.date.today()
    request = False
    for u in users:
        if u['username'] == uname and u['password'] == passw:
            name = u['Name']
            address = u['address']
            phone = u['phone']
    
    for b in book_list:
        if b['book_id'] == bookID:
            b_name = b['book_name']
            b_author = b['book_author']
            request = True
            break
    
    if request:
        file = open("request.txt",'a')
        file.write(f"{date} ) {name} from {address} who's contact no. is {phone} requested to {b_name} of {b_author} book id is {bookID} \n")
        file.close()
    else:
        print("invalid book id")


def view_history(uname,passw):
    his = []
    users = user()
    for u in users:
        if u['username'] == uname and u['password'] == passw:
            for hist in u['history']:
                his.append(hist)
    if len(his)==0:
        print("No history found")
    else:
        print(tabulate(his,headers="keys",tablefmt="fancy_grid"))