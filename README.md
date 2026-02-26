 Many-to-Many Object Relationships Lab
Overview

This project implements a many-to-many relationship between Author and Book using a third class called Contract.

An:

Author can have many Books

Book can have many Authors

The relationship is managed through Contract

The Contract class connects Authors and Books while storing:

Contract date

Royalties earned

This mirrors how many-to-many relationships are implemented in real-world backend systems and databases.

 Relationship Structure

Instead of directly connecting:

Author → Book

We use:

Author ← Contract → Book

Each Contract:

Belongs to one Author

Belongs to one Book

Stores date and royalties

This is a standard many-to-many design pattern.

Models Implemented
 Book

Attributes

title (string)

all (class-level list)

Methods

contracts() → Returns all related contracts

authors() → Returns all related authors

 Author

Attributes

name (string)

all (class-level list)

Methods

contracts() → Returns all related contracts

books() → Returns all related books

sign_contract(book, date, royalties) → Creates new Contract

total_royalties() → Returns total royalties earned

 Contract

Attributes

author (Author instance)

book (Book instance)

date (string)

royalties (integer)

all (class-level list)

Validations

Author must be an Author instance

Book must be a Book instance

Date must be a str

Royalties must be an int

Class Methods

contracts_by_date(date) → Returns all contracts for a specific date

Running Tests

This project uses pytest.

Install pytest:
pip install pytest
Run tests:
pytest

Example Usage
from many_to_many import Author, Book

author = Author("Chimamanda")
book = Book("Half of a Yellow Sun")

contract = author.sign_contract(book, "01/01/2024", 5000)

print(author.books())          
print(book.authors())          
