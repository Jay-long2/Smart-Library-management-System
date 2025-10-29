"""
member.py

Member class for Smart Library Management System.
"""
from typing import List, Dict
from book import Book


class Member:
    def __init__(self, member_id: str, name: str):
        self.member_id = member_id
        self.name = name
        # store borrowed book IDs
        self.borrowed_books: List[str] = []

    def borrow_book(self, book: Book) -> bool:
        """
        Borrow a book if not already borrowed by this member.
        Returns True if borrow was recorded here (library side must reduce copies).
        """
        if book.book_id in self.borrowed_books:
            # already borrowed by this member
            return False
        self.borrowed_books.append(book.book_id)
        return True

    def return_book(self, book: Book) -> bool:
        """
        Return a borrowed book. Returns True if book was removed.
        """
        if book.book_id in self.borrowed_books:
            self.borrowed_books.remove(book.book_id)
            return True
        return False

    def display_member_info(self) -> None:
        """Display member and currently borrowed books (IDs)."""
        borrowed = ", ".join(self.borrowed_books) if self.borrowed_books else "None"
        print(f"ID: {self.member_id} | Name: {self.name} | Borrowed: {borrowed}")

    def to_dict(self) -> Dict:
        return {
            "member_id": self.member_id,
            "name": self.name,
            "borrowed_books": self.borrowed_books
        }

    @classmethod
    def from_dict(cls, data: Dict):
        m = cls(data["member_id"], data["name"])
        m.borrowed_books = data.get("borrowed_books", [])
        return m
