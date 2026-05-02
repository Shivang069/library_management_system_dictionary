import utils
from add import add_books
from show import show_books
from issue import issue_book
from returnn import return_book

def library():
    print("\n-----------------------XTR LIBRARY-----------------------------")
    print("\n----- ENTER YOUR CREDENTIALS ------")
    name = input("\nEnter your name :: ")
    roll_no = int(input("Enter your roll no. :: "))
    utils.name_database.update({name:roll_no})
    print(f'\nHello {name}, Welcome to Library your RFSC Code is ~ {utils.rfsc} ~ \n\n**NOTE : Your RFSC Code will be required to return the book, So Please Note it')
    while True:

        print("\n1.Add books")
        print("2.Show books")
        print("3.Issue book")
        print("4. Return book")
        print("5. Exit")


        choice = int(input("\nSelect the Option :: "))

        if choice == 1:
            add_books()
        elif choice == 2:
            show_books()
        elif choice == 3:
            issue_book()
        elif choice == 4:
            return_book()
        elif choice == 5:
            print("THANK YOU")
            break
        else:
            print("INVALID CHOICE !")

library()