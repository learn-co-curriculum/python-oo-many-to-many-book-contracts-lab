"""
Many-to-Many Relationship Lab

This file implements a many-to-many relationship between
Author and Book using Contract as the intermediary class.

An Author can have many Books.
A Book can have many Authors.
The Contract class connects them.
"""


# ==============================
# Author Class
# ==============================

class Author:
    # Class attribute to store all Author instances
    all = []

    def __init__(self, name):
        """
        Initialize an Author object.

        Args:
            name (str): The name of the author.

        Raises:
            Exception: If name is not a string.
        """
        if not isinstance(name, str):
            raise Exception("Name must be a string")

        self.name = name
        Author.all.append(self)

    def contracts(self):
        """
        Returns:
            list: All Contract instances related to this author.
        """
        return [contract for contract in Contract.all if contract.author == self]

    def books(self):
        """
        Returns:
            list: All Book instances related to this author
            through the Contract intermediary.
        """
        return list(set([contract.book for contract in self.contracts()]))

    def sign_contract(self, book, date, royalties):
        """
        Creates a new Contract between this author and a book.

        Args:
            book (Book): The book being contracted.
            date (str): The date of the contract.
            royalties (int): Royalty amount earned.

        Returns:
            Contract: The newly created contract object.
        """
        return Contract(self, book, date, royalties)

    def total_royalties(self):
        """
        Calculates the total royalties earned by this author
        across all related contracts.

        Returns:
            int: Sum of royalties.
        """
        return sum(contract.royalties for contract in self.contracts())


# ==============================
# Book Class
# ==============================

class Book:
    # Class attribute to store all Book instances
    all = []

    def __init__(self, title):
        """
        Initialize a Book object.

        Args:
            title (str): The title of the book.

        Raises:
            Exception: If title is not a string.
        """
        if not isinstance(title, str):
            raise Exception("Title must be a string")

        self.title = title
        Book.all.append(self)

    def contracts(self):
        """
        Returns:
            list: All Contract instances related to this book.
        """
        return [contract for contract in Contract.all if contract.book == self]

    def authors(self):
        """
        Returns:
            list: All Author instances related to this book
            through the Contract intermediary.
        """
        return list(set([contract.author for contract in self.contracts()]))


# ==============================
# Contract Class (Intermediary)
# ==============================

class Contract:
    # Class attribute to store all Contract instances
    all = []

    def __init__(self, author, book, date, royalties):
        """
        Initialize a Contract object.

        Args:
            author (Author): The author signing the contract.
            book (Book): The book involved in the contract.
            date (str): Contract date.
            royalties (int): Royalty amount.

        All values are validated using property setters.
        """
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties

        Contract.all.append(self)

    # -------------------------
    # Author Property
    # -------------------------
    @property
    def author(self):
        """Returns the author of the contract."""
        return self._author

    @author.setter
    def author(self, value):
        """
        Validates that author is an instance of Author.
        """
        if not isinstance(value, Author):
            raise Exception("author must be Author instance")
        self._author = value

    # -------------------------
    # Book Property
    # -------------------------
    @property
    def book(self):
        """Returns the book of the contract."""
        return self._book

    @book.setter
    def book(self, value):
        """
        Validates that book is an instance of Book.
        """
        if not isinstance(value, Book):
            raise Exception("book must be Book instance")
        self._book = value

    # -------------------------
    # Date Property
    # -------------------------
    @property
    def date(self):
        """Returns the contract date."""
        return self._date

    @date.setter
    def date(self, value):
        """
        Validates that date is a string.
        """
        if not isinstance(value, str):
            raise Exception("date must be string")
        self._date = value

    # -------------------------
    # Royalties Property
    # -------------------------
    @property
    def royalties(self):
        """Returns the royalty amount."""
        return self._royalties

    @royalties.setter
    def royalties(self, value):
        """
        Validates that royalties is an integer.
        """
        if not isinstance(value, int):
            raise Exception("royalties must be int")
        self._royalties = value

    # -------------------------
    # Class Method
    # -------------------------
    @classmethod
    def contracts_by_date(cls, date):
        """
        Returns all contracts that match the given date.

        Args:
            date (str): Date to filter contracts.

        Returns:
            list: Contracts matching the given date.
        """
        return [contract for contract in cls.all if contract.date == date]