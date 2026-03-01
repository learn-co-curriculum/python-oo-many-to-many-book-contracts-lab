class Author:
    all = []
    def __init__(self, name):
        self.name = name

    def contracts():
        pass
    
    def books():
        pass
    
    def sign_contracts(book,date,royalties):
        pass
    
    def total_royalties():
        pass

class Book:
    all = []
    def __init__(self, title):
        self.title = title
        
    def contracts(self):
        pass
    def authors(self):
        pass


class Contract:
    all = []
    def __init__(self,author, book, date , royalties):
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties
        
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

    def contracts_by_date():
        pass