from create import add_member, add_book
from read import list_books, search_books, member_details
from update import update_book_stock, update_member_email
from delete import delete_member, delete_book
from borrow import borrow_book
from return1 import return_book
# from task7_reports import top_borrowed_books, overdue_books, books_per_member

def main():
    while True:
        print("""
------ Library Management ------
1. Register new member
2. Add new book
3. List all books
4. Search books
5. Show member details
6. Update book stock
7. Update member email
8. Delete member
9. Delete book
10. Borrow book
11. Return book
0. Exit
""")
        choice = input("Enter choice: ").strip()
        match choice:
            case "1": print(add_member(input("Name: "), input("Email: ")))
            case "2": print(add_book(input("Title: "), input("Author: "), input("Category: "), int(input("Stock: "))))
            case "3": print(list_books())
            case "4": print(search_books(input("Keyword: ")))
            case "5": print(member_details(int(input("Member ID: "))))
            case "6": print(update_book_stock(int(input("Book ID: ")), int(input("New stock: "))))
            case "7": print(update_member_email(int(input("Member ID: ")), input("New email: ")))
            case "8": print(delete_member(int(input("Member ID: "))))
            case "9": print(delete_book(int(input("Book ID: "))))
            case "10": print(borrow_book(int(input("Member ID: ")), int(input("Book ID: "))))
            case "11": print(return_book(int(input("Borrow Record ID: "))))
            case "0": print("Exiting..."); break
            case _: print("Invalid choice!")

if __name__ == "__main__":
    main()
