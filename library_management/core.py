from lib.admin import *
from lib.login import *
from lib.user import *

user_type = login()

if user_type == 'admin':
    login_access=admin_login()

    while login_access:
        print("     -----Welcome Admin-----")
        choice = task()
        if choice == 1:
            view_books()
        elif choice == 2:
            add_book()
        elif choice == 3:
            remove_book()
        elif choice == 4:
            edit_book()
        elif choice == 5:
            give_book()
        elif choice ==6:
            take_book()
        elif choice ==7:
            view_request()
        elif choice ==8:
            view_user()
        elif choice ==9:
            all_history()
        else:
            login_access = False

elif user_type == 'user':
    login_access,username,password=user_login()
    
    while login_access:
        choice = user_task()
        if choice == 1:
            view_profile(username,password)
        elif choice == 2:
            edit_profile(username,password)
        elif choice == 3:
            view_books()
        elif choice == 4:
            search_book()
        elif choice == 5:
            book_request(username,password)
        elif choice == 6:
            view_history(username,password)
        else:
            login_access = False
