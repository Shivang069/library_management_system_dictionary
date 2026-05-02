import utils
def issue_book():
    bn3 = input("Enter the book name = ")
    if bn3 in utils.books:
        print("\n**NOTE : Above 15 days a charge of extra 10rs will be charged")
        days = int(input("\nenter the no. of days :: "))
        if days <= utils.valid_interval:
            print("\nNO EXTRA CHARGE WILL BE Charged")
            print("\nBOOK IS IssUED TO YOU")
            print(f'\nSrl No. for your book is : {utils.books.get(bn3)}')
            print(f'Book Issued on : {utils.issue_date} || Time : {utils.issue_time}')
            
            utils.issued_books.append(bn3)

            utils.books.pop(bn3)
            
        elif days > utils.valid_interval:
            extended_days = days - utils.valid_interval
            print("THE BOOKS ISSUE EXTENSION FOR :: 15 +",extended_days)
            extended_price = 0
            price = 10
            for i in range(1,extended_days + 1):
                extended_price+=price
            print("\nTo be paid when returning = ₹",extended_price)
            print("\nBook is issued to you") 
            print(f'Srl No. for your book is : {utils.books.get(bn3)}')
            print(f'Book Issued on : {utils.issue_date} || Time : {utils.issue_time}')
            
            utils.issued_books.append(bn3)

            utils.books.pop(bn3)

        else:
            print("NOT available for issuing ")