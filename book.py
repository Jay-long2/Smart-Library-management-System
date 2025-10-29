"""
book.py

Book class for Smart Library Management System.
"""
from typing import Dict


class Book:
    def __init__(self, book_id: str, title: str, author: str, available_copies: int):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available_copies = int(available_copies)
        # borrow_count used for 'most borrowed' feature
        self.borrow_count = 0

    def display_info(self) -> None:
        """Displays book details."""
        print(f"ID: {self.book_id} | Title: {self.title} | Author: {self.author} | "
              f"Available: {self.available_copies} | BorrowedTimes: {self.borrow_count}")

    def update_copies(self, number: int) -> None:
        """
        Update available copies by number (can be negative or positive).
        Raises ValueError if resulting copies would be negative.
        """
        new_val = self.available_copies + int(number)
        if new_val < 0:
            raise ValueError("Cannot reduce copies below zero.")
        self.available_copies = new_val

    def to_dict(self) -> Dict:
        """Serialize to dict for storage."""
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "available_copies": self.available_copies,
            "borrow_count": self.borrow_count
        }

    @classmethod
    def from_dict(cls, data: Dict):
        b = cls(data["book_id"], data["title"], data["author"], data["available_copies"])
        b.borrow_count = int(data.get("borrow_count", 0))
        return b
