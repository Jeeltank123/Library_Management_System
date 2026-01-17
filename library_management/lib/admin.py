import json
import datetime
from tabulate import tabulate
import csv

menu ="""
      +-----------------------+
      |  1) View books        |
      |  2) Add book          |
      |  3) Remove book       |
      |  4) Edit book         |
      |  5) Give book         |
      |  6) Take book         |
      |  7) View request      |
      |  8) View users        |
      |  9) View user history |
      |  10) Exit             |
      +-----------------------+
"""
def task():
    print(menu)
    choice = int(input("=> Enter your choice :"))
    return choice

def user_():
    try:
        with open("user_info.json","r") as f:
            users = json.load(f)
    except:
        users =[]
    return users

def books():
    try:
        with open("books.json","r") as f:
            book_list = json.load(f)
    except:
        book_list = []
    
    return book_list

def json_write(data):
    with open("books.json","w") as f:
        json.dump(data,f,indent=4)
        
def history(name,phone,b_id,token):
    users = user_()
    book_list = books()
    his = {}
    date = str(datetime.date.today())
    
    for u in users:
        if u['Name'] == name and u['phone']==phone:
            for b in book_list:
                if b['book_id'] == b_id:
                    his = {
                        "token": token,
                        "book": b['book_name'],
                        "author": b['book_author'],
                        "date": date
                       }
                    u['history'].append(his)
    with open("user_info.json","w") as f:
        json.dump(users,f,indent=4)
#=====================================================================================================================

def view_books(): 
    book_list = []
    try:
        with open("books.json","r") as f:
            book_list = json.load(f)
        print(tabulate(book_list, headers="keys", tablefmt="fancy_grid"))
    except:
        print("there is no books")
    
def add_book():
    book_list = books()
    book = {}
    
    book_name = input("Enter Book name :").lower()
    book_author = input("Enter author name :").lower()
    book_qty = int(input("Enter quantity :"))
    
    book_found = False
    for b in book_list:
        if b['book_name'] == book_name and b['book_author'] == book_author:
            b['book_qty'] += book_qty
            book_found = True

    if book_found:
        print("Book alrady exists qty add")
    else:
        if len(book_list) == 0:
            book_id = 1
        else:
            book_id = len(book_list) + 1
        
        book["book_id"] = book_id
        book["book_name"] = book_name
        book["book_author"] = book_author
        book["book_qty"] = book_qty

        book_list.append(book)
        print("Book added sucessfulli !")

    json_write(book_list)

def remove_book():
    remove = int(input("Enter Book_ID to remove :"))
    book_list = books()
    found=False
    for i,b in enumerate(book_list):
        if b['book_id'] == remove:
            sure = input(f"Are you sure to remove book of {b['book_name']} (yes/no):").lower()
            if sure == 'y' or sure == 'yes':
                book_list.pop(i)
                print("Book removed")
            json_write(book_list)
            found=True
            break
    if not found:
        print("Book not found")
def edit_book():
    book_list = books()
    found=False
    edit = int(input("Enter book id to edit :"))
    for b in book_list:
        if b['book_id'] == edit:
            sure = input(f"Are you sure to edit book of {b['book_name']} (yes/no):").lower()
            if sure == 'y' or sure == 'yes':

                book_name = input("Enter Book name :").lower()
                book_author = input("Enter author name :").lower()
                book_qty = int(input("Enter quantity :"))

                b["book_name"] = book_name
                b["book_author"] = book_author
                b["book_qty"] = book_qty


                print("Book edit sucessfulli !")
                json_write(book_list)
            found=True
            break
    if not found:
            print("Book Not found")

def give_book():
    book_list = books()
    
    token = 0
    name = input("Enter name :").lower()
    address = input("Enter address :").lower()
    phone = int(input("Enter mobile no :"))
    book_id = int(input("Enter book id:"))
    book = ''
    author = ''
    date = datetime.date.today()
    day = date.strftime("%A")
    time = datetime.datetime.now()
    time = time.strftime("%I:%M:%S %p")
    valid_date = date + datetime.timedelta(days=7)
    status = 'Not submited yet'

    try:
        with open("book_history.csv","r") as file:
            lines = file.readlines()

            if len(lines) <= 1: 
                token = 1
            else:
                last_line = lines[-1]
                last_token = int(last_line.split(",")[0])
                token = last_token + 1

    except FileNotFoundError:
        token = 1
    for b in book_list:
        if b['book_id'] == book_id :
            book = b['book_name']
            author = b['book_author']
            history(name,phone,book_id,token)

            if b['book_qty'] > 0:
                b['book_qty'] -= 1
                json_write(book_list)
                
                with  open("book_history.csv","a",newline="") as file:
                    write_row = csv.writer(file)
                    if token <= 1:
                        write_row.writerow(["Token","Name","Address","Phone no.","Book_id","Book","Author","Date","Day","Time","Valid_date","Submit_date","Status"])
                        write_row.writerow([token,name,address,phone,book_id,book,author,date,day,time,valid_date,"----",status])
                    else:
                        write_row.writerow([token,name,address,phone,book_id,book,author,date,day,time,valid_date,"----",status])

                file2 = open("book_history.txt","a")
                file2.write(f"Token {token} ) {book} of {author} was given to {name} on {day} {date} at {time} \n" )
                print("book issued sucessfully")
                break
            else:
                print("Book is not avilable !")
        else:
            print("Invalid book id")

def take_book():
    book_list = books()
    
    token = input("Enter token number :")
    with open("book_history.csv","r") as f:
        reader = csv.reader(f)
        data = list(reader)
        submit_date = datetime.date.today()
        status = "Submitted"
        found=False
        for line in data[1:]:
            if line[0]== token:
                found=True
                print("CHECKING:", line)
                line[11] = submit_date
                line[12] = status
                print("Book submited!")
                book_id = int(line[4])
                for b in book_list:
                    if int(b['book_id']) == book_id:
                        b['book_qty'] += 1
                        json_write(book_list)
                with open("book_history.csv","w",newline="") as f:
                    writer = csv.writer(f)
                    writer.writerows(data)
        if not found:
            print("Invalid token")

def view_request():
    with open("request.txt","r") as f:
        print(f.read())

def view_user():
    users = user_()
    user_list = []
    if len(users) > 0:
        for u in users:
            user = {}
            user['Name'] = u['Name']
            user['Address'] = u['address']
            user['Contact'] = u['phone']

            user_list.append(user)
        
        print(tabulate(user_list,headers="keys",tablefmt="fancy_grid"))

    else:
        print("No user found")

def all_history():
    his = []
    users = user_()
    for u in users:
        if len(u['username']) > 0:
            for hist in u['history']:
                hist['Name'] = u["Name"]
                his.append(hist)
    print(tabulate(his,headers="keys",tablefmt="fancy_grid"))