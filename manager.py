"""manager.py - BookManager: წიგნების სიის მართვა + JSON შენახვა."""
import json
import os

from models import Book, book_from_dict


class BookManager:
    """მართავს წიგნების სიას. UI-ისგან დამოუკიდებელია."""

    def __init__(self, file_path: str = "books.json"):
        self.file_path = file_path
        self.books: list[Book] = []
        self.load()  # გაშვებისას ვტვირთავთ ძველ მონაცემებს

    def add_book(self, book: Book) -> None:
        """ახალი წიგნის დამატება (დუბლიკატს არ ვუშვებთ)."""
        for b in self.books:
            if b.title.lower() == book.title.lower() and b.author.lower() == book.author.lower():
                raise ValueError("ასეთი წიგნი უკვე არსებობს.")
        self.books.append(book)
        self.save()

    def list_books(self) -> list[Book]:
        """ყველა წიგნის სია."""
        return list(self.books)

    def search_by_title(self, query: str) -> list[Book]:
        """ძებნა სათაურით (დიდი/პატარა ასო არ ითვლება, საკმარისია ნაწილობრივი დამთხვევა)."""
        query = query.strip().lower()
        return [b for b in self.books if query in b.title.lower()]

    # ---------- ფაილებთან მუშაობა ----------
    def save(self) -> None:
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump([b.to_dict() for b in self.books], f, ensure_ascii=False, indent=2)

    def load(self) -> None:
        if not os.path.exists(self.file_path):
            return
        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                self.books = [book_from_dict(d) for d in json.load(f)]
        except (json.JSONDecodeError, KeyError, ValueError):
            print("⚠ ფაილი დაზიანებულია, იწყება ცარიელი სიით.")
            self.books = []
