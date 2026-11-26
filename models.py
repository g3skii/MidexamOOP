"""models.py - წიგნის კლასები: Book (ძირითადი) და EBook (მემკვიდრე)."""
from datetime import datetime


class Book:
    """წიგნი: სათაური, ავტორი, გამოცემის წელი.
    ატრიბუტები private-ია (ინკაფსულაცია), წვდომა property-ებით, ვალიდაციით."""

    MIN_YEAR = 1000

    def __init__(self, title: str, author: str, year: int):
        # ყველა მინიჭება setter-ებზე გადის, ამიტომ ვალიდაცია ავტომატურია
        self.title = title
        self.author = author
        self.year = year

    # ---------- სათაური ----------
    @property
    def title(self) -> str:
        return self.__title

    @title.setter
    def title(self, value: str):
        value = value.strip()
        if not value:
            raise ValueError("სათაური ცარიელი ვერ იქნება.")
        self.__title = value

    # ---------- ავტორი ----------
    @property
    def author(self) -> str:
        return self.__author

    @author.setter
    def author(self, value: str):
        value = value.strip()
        if len(value) < 2:
            raise ValueError("ავტორის სახელი მინიმუმ 2 სიმბოლო უნდა იყოს.")
        self.__author = value

    # ---------- წელი ----------
    @property
    def year(self) -> int:
        return self.__year

    @year.setter
    def year(self, value: int):
        current = datetime.now().year
        if not isinstance(value, int) or not (self.MIN_YEAR <= value <= current):
            raise ValueError(f"წელი უნდა იყოს {self.MIN_YEAR}-{current} შუალედში.")
        self.__year = value

    def describe(self) -> str:
        """წიგნის აღწერა. შვილობილი კლასი გადააფარებს (პოლიმორფიზმი)."""
        return f"'{self.title}' - {self.author} ({self.year})"

    def to_dict(self) -> dict:
        """ობიექტი -> dict (JSON-ში შესანახად)."""
        return {"type": "book", "title": self.title,
                "author": self.author, "year": self.year}


class EBook(Book):
    """ელექტრონული წიგნი: მემკვიდრეობს Book-ისგან და უმატებს ფაილის ზომას."""

    def __init__(self, title: str, author: str, year: int, size_mb: float):
        super().__init__(title, author, year)  # მშობლის კონსტრუქტორი
        if size_mb <= 0:
            raise ValueError("ფაილის ზომა დადებითი უნდა იყოს.")
        self.size_mb = size_mb

    def describe(self) -> str:
        """პოლიმორფიზმი: იგივე მეთოდი, განსხვავებული შედეგი."""
        return f"{super().describe()} [E-book, {self.size_mb} MB]"

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["type"] = "ebook"
        data["size_mb"] = self.size_mb
        return data


def book_from_dict(data: dict) -> Book:
    """dict -> შესაბამისი კლასის ობიექტი."""
    if data.get("type") == "ebook":
        return EBook(data["title"], data["author"], data["year"], data["size_mb"])
    return Book(data["title"], data["author"], data["year"])
