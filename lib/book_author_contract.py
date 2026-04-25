# lib/book_author_contract.py

class Book:
    all = []

    def __init__(self, title):
        self.title = title
        Book.all.append(self)  # Add to the list of all books

    def contracts(self):
        """Return all contracts associated with this book."""
        return [contract for contract in Contract.all if contract.book == self]

    def authors(self):
        """Return all authors associated with this book through contracts."""
        return [contract.author for contract in Contract.all if contract.book == self]


class Author:
    all = []

    def __init__(self, name):
        self.name = name
        Author.all.append(self)  # Add to the list of all authors

    def contracts(self):
        """Return all contracts associated with this author."""
        return [contract for contract in Contract.all if contract.author == self]

    def books(self):
        """Return all books associated with this author through contracts."""
        return [contract.book for contract in Contract.all if contract.author == self]

    def sign_contract(self, book, date, royalties):
        """Create and return a contract between the author and a book."""
        return Contract(self, book, date, royalties)

    def total_royalties(self):
        """Return the total royalties from all contracts."""
        return sum(contract.royalties for contract in self.contracts())


class Contract:
    all = []

    def __init__(self, author, book, date, royalties):
        if not isinstance(author, Author):
            raise Exception("Author must be an instance of the Author class.")
        if not isinstance(book, Book):
            raise Exception("Book must be an instance of the Book class.")
        if not isinstance(date, str):
            raise Exception("Date must be an instance of str.")
        if not isinstance(royalties, int):
            raise Exception("Royalties must be an instance of int.")

        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties
        Contract.all.append(self)  # Add to the list of all contracts

    @classmethod
    def contracts_by_date(cls, date):
        """Return all contracts that match the given date."""
        return [contract for contract in cls.all if contract.date == date]
    