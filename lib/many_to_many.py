
# This Class represents an author who can sign contracts for many books

class Author:

    # Class attribute
    all = []                        # store every author instance

    def __init__(self, name):
        self.name = name

        # Add this author to the class attribute list 
        Author.all.append(self)

    # Return all contracts belonging to this author
    def contracts(self):
        return [
            contract for contract in Contract.all
            if contract.author == self

        ]

    # Return all books connected to this author through contracts
    def books(self):
        return [
            contract.book for contract in self.contracts()
        
        ]

    # Create and return a contract between this author and a book 
    def sign_contract(self, book, date, royalties):

        return Contract(self, book, date, royalties)

    # Support the plural method for signed contracts
    def sign_contracts(self, book, date, royalties):

        return self.sign_contract(book, date, royalties)

    # Calculate the total royalties earned from all contracts 
    def total_royalties(self):
        return sum(

            contract.royalties for contract in self.contracts()
        )

# This Class represent a Book that can have multiple Authors

class Book:

    # Class attribute
    all = []          # Stores every Book instance

    def __init__(self, title):
        
        self.title = title

        # Add this book to the class attribute list
        Book.all.append(self)


    # Return all contracts associated with this book 
    def contracts(self):
        
        return [
            contract for contract in Contract.all
            if contract.book == self

        ] 

    # Return all authors connected to this book through contracts 
    def authors(self):

        return [
            contract.author for contract in self.contracts()

        ]

# Connects  an Author to a Book 

class Contract:

    # Class attribute
    all = []                # stores every Contract instance


    def __init__(self, author, book, date, royalties):

        # Use property setters to validate incoming values 

        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties

        # Store the contract after all validation pass

        Contract.all.append(self)

    # Validate that author is an Author instance

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, author):
        if not isinstance(author, Author):
            raise Exception("Author must be an Author instance")
        self._author = author 

    # Validate that book is a Book instance
   
    @property 
    def book(self):

        return self._book 

    @book.setter
    def book(self, book):        
        if not isinstance(book, Book):
            raise Exception("Book must be a Book inistance")
        self._book = book

    # Validate that date is a string 

    @property 
    def date(self):

        return self._date

    @date.setter
    def date(self, date):
        if not isinstance(date, str):
            raise Exception("Date must be a string")
        self._date = date

    # Validate that royalties is an integer
    @property 
    def royalties(self):
        return self._royalties

    @royalties.setter
    def royalties(self, royalties):
        if not isinstance(royalties, int):
            raise Exception("Royalties must be an integer")
        self._royalties = royalties

    # Return all contracts matching the supplied date 

    @classmethod
    def  contracts_by_date(cls, date):

        return [
            contract for contract in cls.all
            if contract.date == date 

        ]
            




























