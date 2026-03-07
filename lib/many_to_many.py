# Many-to-Many Relationship: Authors, Books, Contracts

class Book:
    all = []  # Tracks all book instances
    
    def __init__(self, title):
        self.title = title
        Book.all.append(self)
    
    def contracts(self):
        # Return list of contracts for this book
        return [contract for contract in Contract.all if contract.book == self]
    
    def authors(self):
        # Return list of authors through Contract intermediary
        return [contract.author for contract in self.contracts()]


class Author:
    all = []  # Tracks all author instances
    
    def __init__(self, name):
        self.name = name
        Author.all.append(self)
    
    def contracts(self):
        # Return list of contracts for this author
        return [contract for contract in Contract.all if contract.author == self]
    
    def books(self):
        # Return list of books through Contract intermediary
        return [contract.book for contract in self.contracts()]
    
    def sign_contract(self, book, date, royalties):
        # Create and return new Contract between author and book
        return Contract(self, book, date, royalties)
    
    def total_royalties(self):
        # Return total royalties from all contracts
        return sum(contract.royalties for contract in self.contracts())


class Contract:
    all = []  # Tracks all contract instances
    
    def __init__(self, author, book, date, royalties):
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties
        Contract.all.append(self)
    
    @property
    def author(self):
        return self._author
    
    @author.setter
    def author(self, value):
        # Validate author is an Author instance
        if not isinstance(value, Author):
            raise Exception("author must be an instance of Author class")
        self._author = value
    
    @property
    def book(self):
        return self._book
    
    @book.setter
    def book(self, value):
        # Validate book is a Book instance
        if not isinstance(value, Book):
            raise Exception("book must be an instance of Book class")
        self._book = value
    
    @property
    def date(self):
        return self._date
    
    @date.setter
    def date(self, value):
        # Validate date is a string
        if not isinstance(value, str):
            raise Exception("date must be a string")
        self._date = value
    
    @property
    def royalties(self):
        return self._royalties
    
    @royalties.setter
    def royalties(self, value):
        # Validate royalties is an integer
        if not isinstance(value, int):
            raise Exception("royalties must be an integer")
        self._royalties = value
    
    @classmethod
    def contracts_by_date(cls, date):
        # Return all contracts with the specified date
        return [contract for contract in cls.all if contract.date == date]