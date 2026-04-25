class Author:
    all = []

    def __init__(self, name):
        self.name = name
        self._contracts = []  # Keep track of contracts for this author
        Author.all.append(self)  # Add the author to the global list

    def contracts(self):
        """Returns a list of contracts the author is a part of"""
        return self._contracts

    def books(self):
        """Returns a list of books the author is associated with"""
        return [contract.book for contract in self._contracts]

    def sign_contract(self, book, date, royalties):
        """Create and sign a contract for the author with a book"""
        contract = Contract(self, book, date, royalties)
        self._contracts.append(contract)  # Add contract to the author's contracts
        return contract

    def total_royalties(self):
        """Returns the total royalties for this author"""
        return sum(contract.royalties for contract in self._contracts)


class Book:
    all = []

    def __init__(self, title):
        self.title = title
        self._contracts = []  # Keep track of contracts for this book
        Book.all.append(self)  # Add the book to the global list

    def contracts(self):
        """Returns a list of contracts associated with the book"""
        return self._contracts

    def authors(self):
        """Returns a list of authors associated with the book"""
        return [contract.author for contract in self._contracts]


class Contract:
    all = []

    def __init__(self, author, book, date, royalties):
        if not isinstance(author, Author):
            raise Exception("Author must be an instance of Author")
        if not isinstance(book, Book):
            raise Exception("Book must be an instance of Book")
        if not isinstance(date, str):
            raise Exception("Date must be a string")
        if not isinstance(royalties, int):
            raise Exception("Royalties must be an integer")

        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties

        author._contracts.append(self)  # Add contract to author's list of contracts
        book._contracts.append(self)  # Add contract to book's list of contracts
        Contract.all.append(self)  # Add contract to global list

    @classmethod
    def contracts_by_date(cls, date):
        """Returns a list of contracts sorted by a given date"""
        return sorted(
            [contract for contract in cls.all if contract.date == date],
            key=lambda x: x.date,
        )
    