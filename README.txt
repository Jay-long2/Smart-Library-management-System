Smart Library Management System - README

Files:
- book.py
- member.py
- storage.py
- library.py
- main.py
- books.txt         (auto-created on first save)
- members.txt       (auto-created on first save)
- transactions.txt  (auto-created on first transaction)

How to run:
1. Ensure Python 3.8+ is installed.
2. Put all files into one directory, e.g., smart_library/.
3. From terminal, cd into that directory.
4. Run: python main.py

Notes & assumptions:
- Persistent storage: books.txt and members.txt are JSON-lines files (one JSON object per line).
- transactions.txt is a human-readable log (timestamp | BORROW/RETURN | member | book).
- Borrow/return lookups use exact title match (case-insensitive). You can search authors by fragment.
- Member.borrow_book and Member.return_book take Book objects; the Library class coordinates updating copies and logs.
- No limit on number of books a member can borrow (you can add a limit easily).
- All input errors are handled with user-friendly messages.

Extra features included (beyond required menu):
- Most borrowed book (option 8)
- Transaction history (option 9)
- Search by author (option 10)

Author: (Generated assistant) - adapt name if needed.
