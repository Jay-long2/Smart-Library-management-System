"""
main.py

Menu-driven program for Smart Library Management System.
Fulfils assignment menu (1-7) and exposes extra features (8-10).
"""
from library import Library
from book import Book
from member import Member

def main():
    lib = Library()

    MENU = """
===== SMART LIBRARY MANAGEMENT SYSTEM =====

1. Add New Book
2. Add New Member
3. Display All Books
4. Display All Members
5. Borrow Book
6. Return Book
7. Exit


"""

    while True:
        print(MENU)
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            book_id = input("Enter Book ID: ").strip()
            title = input("Enter Title: ").strip()
            author = input("Enter Author: ").strip()
            try:
                copies = int(input("Enter Available Copies: ").strip())
            except ValueError:
                print("Invalid copies number. Operation cancelled.")
                continue
            try:
                b = Book(book_id, title, author, copies)
                lib.add_book(b)
                print("Book added successfully!")
            except ValueError as e:
                print("Error:", e)

        elif choice == "2":
            member_id = input("Enter Member ID: ").strip()
            name = input("Enter Name: ").strip()
            try:
                m = Member(member_id, name)
                lib.add_member(m)
                print("Member added successfully!")
            except ValueError as e:
                print("Error:", e)

        elif choice == "3":
            lib.display_all_books()

        elif choice == "4":
            lib.display_all_members()

        elif choice == "5":
            member_id = input("Enter Member ID: ").strip()
            title = input("Enter Book Title: ").strip()
            lib.borrow_transaction(member_id, title)

        elif choice == "6":
            member_id = input("Enter Member ID: ").strip()
            title = input("Enter Book Title: ").strip()
            lib.return_transaction(member_id, title)

        elif choice == "7":
            print("Exiting. Goodbye!")
            break

        elif choice == "8":
            lib.most_borrowed_book()

        elif choice == "9":
            lib.transaction_history()

        elif choice == "10":
            author = input("Enter author name or fragment to search: ").strip()
            found = lib.find_books_by_author(author)
            if not found:
                print(f"No books found by author matching '{author}'.")
            else:
                for b in found:
                    b.display_info()

        else:
            print("Invalid choice. Please select a valid option.")

if __name__ == "__main__":
    main()
