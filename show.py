import utils
def show_books():
    bn2 = input("ENTER THE BOOK NAME :: ")
    if bn2 in utils.books:
        print("\n------BOOK AVAILABLE------")
    else:
        print("\nBook is not available !! PLease contact support@gmail.com")
