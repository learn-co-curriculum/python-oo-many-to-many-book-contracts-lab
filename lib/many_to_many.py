class Author:
    all = []
    def __init__(self, name):
        self.name = name

    def contracts(self,):
        return [c for c in Contract.all if c.author == self]
    
    def books(self):
        return [c.book for c in self.contracts()]
    
    def sign_contract(self, book, date, royalties):
        new_contract = Contract(self, book, date, royalties)
        return new_contract
    
    def total_royalties(self):
        total_royalties = [c.royalties for c in self.contracts()]
        return sum(total_royalties)

class Book:
    all = []
    def __init__(self, title):
        self.title = title
        
    def contracts(self):
        return[b for b in Contract.all if b.book == self]
    
    def authors(self):
        return[b.author for b  in self.contracts()]


class Contract:
    all = []
    def __init__(self,author, book, date , royalties):
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties
        Contract.all.append(self)
        
#Author validation     
    @property
    def author(self):
        return self._author
    
    @author.setter
    def author(self, author):
        if isinstance(author, Author):
            self._author = author
        else:
            raise ValueError
# Book validation     
    @property
    def book(self):
        return self._book
    
    @book.setter
    def book(self, book):
        if isinstance(book, Book):
            self._book  = book
        else:
            raise ValueError
#Date validation    
    @property
    def date(self):
        return self._date
    
    @date.setter
    def date(self,date):
        if isinstance(date, str):
            self._date = date
        else:
            raise ValueError
#Royalties validation    
    @property
    def royalties(self):
        return self._royalties
    
    @royalties.setter
    def royalties(self, royalties):
        if isinstance(royalties, int):
            self._royalties = royalties
        else:
            raise ValueError
    @classmethod
    def contracts_by_date(cls, date):
        return [d for d in cls.all if d.date == date]