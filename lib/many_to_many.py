class Author:
    all = []

    def __init__(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Author.name must be a non-empty string")
        self._name = name.strip()
        Author.all.append(self)

    @property
    def name(self):
        return self._name

    def __repr__(self):
        return f"Author({self.name!r})"

    def contracts(self):
        # returns all Contract instances where this author is the author
        return [c for c in Contract.all if c.author is self]

    def books(self):
        # unique books via this author's contracts
        seen = set()
        result = []
        for c in self.contracts():
            if id(c.book) not in seen:
                seen.add(id(c.book))
                result.append(c.book)
        return result

    def sign_contract(self, book, date, royalties):
        # NOTE: method name must be singular to match the tests
        return Contract(author=self, book=book, date=date, royalties=royalties)

    def total_royalties(self):
        return sum(c.royalties for c in self.contracts())


# lib/many_to_many.py

class Book:
    all = []

    def __init__(self, title):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Book.title must be a non-empty string")
        self._title = title.strip()
        Book.all.append(self)

    @property
    def title(self):
        return self._title

    def __repr__(self):
        return f"Book({self.title!r})"

    def contracts(self):
        # works once Contract is defined below
        return [c for c in Contract.all if c.book is self]

    def authors(self):
        seen = set()
        result = []
        for c in self.contracts():
            if id(c.author) not in seen:
                seen.add(id(c.author))
                result.append(c.author)
        return result


class Contract:
    all = []

    def __init__(self, author, book, date, royalties):
        # validate via setters
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties
        Contract.all.append(self)

    def __repr__(self):
        return (
            f"Contract(author={self.author!r}, book={self.book!r}, "
            f"date={self.date!r}, royalties={self.royalties!r})"
        )

    # ---- validated properties ----
    @property
    def author(self):
        return self._author
    @author.setter
    def author(self, value):
        if not isinstance(value, Author):
            raise TypeError("Contract.author must be an instance of Author")
        self._author = value

    @property
    def book(self):
        return self._book
    @book.setter
    def book(self, value):
        if not isinstance(value, Book):
            raise TypeError("Contract.book must be an instance of Book")
        self._book = value

    @property
    def date(self):
        return self._date
    @date.setter
    def date(self, value):
        if not isinstance(value, str):
            raise TypeError("Contract.date must be a string")
        self._date = value

    @property
    def royalties(self):
        return self._royalties
    @royalties.setter
    def royalties(self, value):
        if not isinstance(value, int):
            raise TypeError("Contract.royalties must be an int")
        self._royalties = value

    # ---- class method ----
    @classmethod
    def contracts_by_date(cls, date):
        if not isinstance(date, str):
            raise ValueError("contracts_by_date requires a string date")
        return [c for c in cls.all if c.date == date]
