class books:
    all = []
    def __init__(self, title: str):
        self.title = title
        books.all.append(self)

    def  contracts(self):
        return [contract for contract in contracts.all if contract.book == self]  

    def authors(self):
        return [contract.author for contract in self.contracts()]
    
    def __str__(self):
        return f"Book: {self.title}"
    
class authors:
    all = []
    # list of all authors

    def __init__(self, name: str):
        self.name = name
        authors.all.append(self)
    def contracts(self):
        return [contract for contract in contracts.all if contract.author == self]
    
    def books(self):
        return [contract.book for contract in self.contracts()]
    
    def sign_contract(self, book,date:str,royalties:int):
        return contracts(self, book, date, royalties)
    
    def total_royalties(self):
        return sum([contract.royalties for contract in self.contracts()])
    
    def __str__(self):
        return f"Author: {self.name}"

class contracts:
    all = []

    def __init__(self, author: authors, book: books, date:str, royalties:int):
        if not isinstance(author, authors):

            raise TypeError("author must be an instance of authors")
        if not isinstance(book, books):

            raise TypeError("book must be an instance of books")
        if not isinstance(date, str):
            raise TypeError("date must be a string")
        
        if not isinstance(royalties, int):
            raise TypeError("royalties must be an integer")
        
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties
        contracts.all.append(self)
    
    @classmethod
    def all_contracts(cls,date:str):
        return [contract for contract in cls.all if contract.date == date]  

    def __str__(self):
        return f"Contract: {self.author.name} - {self.book.title} - {self.date} - {self.royalties}" 
    