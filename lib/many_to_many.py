class Author:
    all = []

    def __init__(self, name):
        self.name = name
        Author.all.append(self)
    
    #This method should return a list of related contracts
    def contracts(self):
        return[contract for contract in Contract.all if contract.author == self]
    
    #This method should return a list of related books using the Contract class as an intermediary
    def books(self):
        return [contract.book for contract in self.contracts()]
    
    #This method should create and return a new Contract object between the author and the specified book with the specified date and royalties
    def sign_contract(self, book, date, royalties):
        return Contract(self, book, date, royalties)
    
    #This method should return the total amount of royalties that the author has earned from all of their contracts
    def total_royalties(self):
        return sum(contract.royalties for contract in self.contracts())


class Book:
    all = []

    def __init__(self, title):
        self.title = title
        Book.all.append(self)

    #This method should return a list of related contracts
    def contracts(self):
        return [contract for contract in Contract.all if contract.book == self]
    
    #This method should return a list of related authors using the Contract class as an intermediary
    def authors(self):
        return [contract.author for contract in self.contracts()]


class Contract:
    all=[]

    def __init__(self, author, book, date, royalties):
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties
        Contract.all.append(self)

    #All properties should raise an exception if not valid
    @property
    def author(self):
        return self._author
    
    @author.setter
    def author(self, value):
        if not isinstance(value, Author):
            raise TypeError("author must be an Author instance")
        self._author = value

    @property
    def book(self):
        return self._book 
    
    @book.setter
    def book(self, value):
        if not isinstance(value, Book):
            raise TypeError("book must be a Book instance")
        self._book = value
        
    @property
    def date(self):
        return self._date
    
    @date.setter
    def date(self, value):
        if not isinstance(value, str):
            raise TypeError("date must be a string")
        self._date = value

    @property
    def royalties(self):
        return self._royalties
    
    @royalties.setter
    def royalties(self, value):
        if not isinstance(value, int):
            raise TypeError("royalties must be an integer")
        self._royalties = value

    #This method should return all contracts that have the same date as the date passed into the method.
    @classmethod
    def contracts_by_date(cls, date):
        return [contract for contract in cls.all if contract.date == date]