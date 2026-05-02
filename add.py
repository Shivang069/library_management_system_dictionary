import utils
def add_books():
    while True:
        bn = input("enter the book name :: ")
        srl = int(input("Enter the sr. no of book :: "))
        utils.books.update({bn:srl})
        print("\nBook added to library\n")
        print(bn,"\ncan be seen now in library")
        break