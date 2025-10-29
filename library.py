"""
library.py

Library class implementing the required behaviour:
- add_book, add_member
- display_all_books, display_all_members
- borrow_transaction(member_id, book_title)
- return_transaction(member_id, book_title)

Uses files:
- books.txt
- members.txt
- transactions.txt
"""
from typing import List, Optional
from book import Book
from member import Member
import storage
import datetime

BOOKS_FILE = "books.txt"
MEMBERS_FILE = "members.txt"
TRANSACTIONS_FILE = "transactions.txt"


class Library:
    def __init__(self):
        self.books: List[Book] = []
        self.members: List[Member] = []
        self.load_data()

    # Persistence
    def load_data(self) -> None:
        books_data = storage.load_jsonl(BOOKS_FILE)
        self.books = [Book.from_dict(b) for b in books_data]

        members_data = storage.load_jsonl(MEMBERS_FILE)
        self.members = [Member.from_dict(m) for m in members_data]

    def save_data(self) -> None:
        storage.save_jsonl(BOOKS_FILE, [b.to_dict() for b in self.books])
        storage.save_jsonl(MEMBERS_FILE, [m.to_dict() for m in self.members])

    def append_transaction(self, record: str) -> None:
        storage.append_line(TRANSACTIONS_FILE, record)

    # Book management
    def add_book(self, book: Book) -> None:
        if any(b.book_id == book.book_id for b in self.books):
            raise ValueError(f"Book ID {book.book_id} already exists.")
        self.books.append(book)
        self.save_data()

    def find_book_by_title(self, title: str) -> Optional[Book]:
        for b in self.books:
            if b.title.strip().lower() == title.strip().lower():
                return b
        return None

    def find_books_by_author(self, author_fragment: str) -> List[Book]:
        return [b for b in self.books if author_fragment.strip().lower() in b.author.lower()]

    def display_all_books(self) -> None:
        if not self.books:
            print("No books in the library.")
            return
        for b in self.books:
            b.display_info()

    def find_book_by_id(self, book_id: str) -> Optional[Book]:
        for b in self.books:
            if b.book_id == book_id:
                return b
        return None

    # Member management
    def add_member(self, member: Member) -> None:
        if any(m.member_id == member.member_id for m in self.members):
            raise ValueError(f"Member ID {member.member_id} already exists.")
        self.members.append(member)
        self.save_data()

    def find_member(self, member_id: str) -> Optional[Member]:
        for m in self.members:
            if m.member_id == member_id:
                return m
        return None

    def display_all_members(self) -> None:
        if not self.members:
            print("No members in the library.")
            return
        for m in self.members:
            m.display_member_info()

    # Transactions
    def borrow_transaction(self, member_id: str, book_title: str) -> None:
        member = self.find_member(member_id)
        if not member:
            print(f"Member {member_id} not found.")
            return

        book = self.find_book_by_title(book_title)
        if not book:
            print(f"Book titled '{book_title}' not found.")
            return

        if book.available_copies <= 0:
            print(f"'{book.title}' is currently unavailable.")
            return

        # Attempt to record borrow on member
        success = member.borrow_book(book)
        if not success:
            print(f"Member {member_id} already borrowed '{book.title}'.")
            return

        try:
            book.update_copies(-1)
        except ValueError:
            # shouldn't happen due to check above, but guard anyway
            print("Error updating book copies.")
            # roll back member's borrowed_books
            member.return_book(book)
            return

        book.borrow_count += 1
        self.save_data()

        time_stamp = datetime.datetime.now().isoformat(sep=" ", timespec="seconds")
        record = f"{time_stamp} | BORROW | Member:{member.member_id} | Book:{book.book_id} | Title:{book.title}"
        self.append_transaction(record)
        print(f"Book '{book.title}' borrowed successfully by {member.name}.")

    def return_transaction(self, member_id: str, book_title: str) -> None:
        member = self.find_member(member_id)
        if not member:
            print(f"Member {member_id} not found.")
            return

        book = self.find_book_by_title(book_title)
        if not book:
            print(f"Book titled '{book_title}' not found in library records.")
            return

        if book.book_id not in member.borrowed_books:
            print(f"Member {member_id} did not borrow '{book.title}'.")
            return

        returned = member.return_book(book)
        if not returned:
            print("Error returning the book.")
            return

        # increment available copies
        book.update_copies(1)
        self.save_data()

        time_stamp = datetime.datetime.now().isoformat(sep=" ", timespec="seconds")
        record = f"{time_stamp} | RETURN | Member:{member.member_id} | Book:{book.book_id} | Title:{book.title}"
        self.append_transaction(record)
        print(f"Book '{book.title}' returned successfully by {member.name}.")

    # Extra features
    def most_borrowed_book(self) -> None:
        if not self.books:
            print("No books available.")
            return
        most = max(self.books, key=lambda x: x.borrow_count)
        if most.borrow_count == 0:
            print("No borrows recorded yet.")
            return
        print("Most borrowed book:")
        most.display_info()

    def transaction_history(self) -> None:
        try:
            with open(TRANSACTIONS_FILE, "r", encoding="utf-8") as f:
                lines = [l.strip() for l in f if l.strip()]
                if not lines:
                    print("No transactions yet.")
                    return
                for ln in lines:
                    print(ln)
        except FileNotFoundError:
            print("No transactions yet.")
