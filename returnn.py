import utils
def return_book():
    verf = int(input("Enter your RFSC Code :: "))
    if verf == utils.rfsc:
        rtn = input("Enter the Book you want to return :: ")
        if rtn in utils.issued_books:
            srl = int(input("enter Srl :: "))
            print("\nBOOK Succesfully returned")
            utils.issued_books.remove(rtn)
            utils.books.update({rtn:srl})     

        elif rtn not in utils.issued_books:
            print("\nnot issued at issuing time")
            print("\nNOTE : A fine of 500 will be imposed as the book is taken without issuing")
            wpm_book = input("\nenter the book name :: ")
            if wpm_book in utils.books and wpm_book in utils.books_price:
                fine = 500
                print("\nTotal price to be paid before returning :: ₹",fine)
            else:
                print("\nNot a valid case")
                print("\nPlease contact lib.support96@gmail.com")
    else:
        print("Wrong RFSC Code !")


