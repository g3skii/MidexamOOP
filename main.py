"""main.py - კონსოლის მენიუ მომხმარებლის ინტერფეისი + სადემონსტრაციო მაგალითი."""
from manager import BookManager
from models import Book, EBook

MENU = """
===== წიგნების მართვა =====
1. წიგნის დამატება
2. ყველა წიგნის ნახვა
3. წიგნის ძებნა სათაურით
4. მაგალითის დემონსტრაცია
0. გასვლა
"""


def ask_int(prompt: str) -> int:
    """ითხოვს მთელ რიცხვს, სანამ სწორს არ შეიყვანენ."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("⚠ შეიყვანეთ მთელი რიცხვი.")


def add_book_ui(manager: BookManager) -> None:
    title = input("სათაური: ")
    author = input("ავტორი: ")
    year = ask_int("გამოცემის წელი: ")
    if input("ელექტრონულია? (y/n): ").strip().lower() == "y":
        try:
            size = float(input("ზომა MB-ში: "))
        except ValueError:
            raise ValueError("ზომა უნდა იყოს რიცხვი.")
        book = EBook(title, author, year, size)
    else:
        book = Book(title, author, year)
    manager.add_book(book)
    print("✓ წიგნი დაემატა.")


def show_books(books: list[Book]) -> None:
    if not books:
        print("წიგნები ვერ მოიძებნა.")
        return
    for i, b in enumerate(books, 1):
        print(f"{i}. {b.describe()}") 


def demo() -> None:
    """მაგალითი: დამატება, სიის ნახვა, ძებნა (დროებით ფაილზე, რეალურ მონაცემებს არ ეხება)."""
    print("\n--- დემო ---")
    m = BookManager("demo_books.json")
    m.books = []  
    m.add_book(Book("The Hobbit", "J.R.R. Tolkien", 1937))
    m.add_book(EBook("Clean Code", "Robert Martin", 2008, 4.5))
    m.add_book(Book("Dune", "Frank Herbert", 1965))
    print("ყველა წიგნი:")
    show_books(m.list_books())
    print("\nძებნა 'clean':")
    show_books(m.search_by_title("clean"))
    import os
    os.remove("demo_books.json")


def main() -> None:
    manager = BookManager()
    while True:
        print(MENU)
        choice = input("აირჩიეთ: ").strip()
        try:
            if choice == "1":
                add_book_ui(manager)
            elif choice == "2":
                show_books(manager.list_books())
            elif choice == "3":
                show_books(manager.search_by_title(input("სათაური: ")))
            elif choice == "4":
                demo()
            elif choice == "0":
                print("ნახვამდის!")
                break
            else:
                print("⚠ არასწორი არჩევანი.")
        except ValueError as e:
            print(f"⚠ შეცდომა: {e}")


if __name__ == "__main__":
    main()
