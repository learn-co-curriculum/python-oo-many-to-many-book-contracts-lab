class Book:
    # class-level list to keep track of every Book instance
    all = []

    def __init__(self, title):
        # store the book title
        self.title = title
        # automatically register this book
        Book.all.append(self)

    def contracts(self):
        # grab every contract that belongs to this book
        return [contract for contract in Contract.all if contract.book is self]

    def authors(self):
        # pull the authors from this book's contracts
        return [contract.author for contract in self.contracts()]


class Author:
    # class-level list to track all authors
    all = []

    def __init__(self, name):
        # store the author's name
        self.name = name
        # automatically register this author
        Author.all.append(self)

    def contracts(self):
        # find all contracts signed by this author
        return [contract for contract in Contract.all if contract.author is self]

    def books(self):
        # return all books this author has contracts for
        return [contract.book for contract in self.contracts()]

    def sign_contract(self, book, date, royalties):
        # create and return a new contract tying this author to a book
        return Contract(self, book, date, royalties)

    def total_royalties(self):
        # add up all royalties from this author's contracts
        return sum(contract.royalties for contract in self.contracts())


class Contract:
    # class-level list to track every contract ever created
    all = []

    def __init__(self, author, book, date, royalties):
        # basic type checks so bad data doesn't sneak in
        if not isinstance(author, Author):
            raise Exception("author must be an Author instance")
        if not isinstance(book, Book):
            raise Exception("book must be a Book instance")
        if not isinstance(date, str):
            raise Exception("date must be a string")
        if not isinstance(royalties, int):
            raise Exception("royalties must be an integer")

        # assign relationships and data
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties

        # automatically register this contract
        Contract.all.append(self)

    @classmethod
    def contracts_by_date(cls, date):
        # return all contracts that match a specific date
        return [contract for contract in cls.all if contract.date == date]
