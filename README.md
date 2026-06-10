# Books–Authors Contracts Model

## Overview

This project models a publishing system where Authors and Books are connected through 

### Contracts.

An Author can write many books
A Book can have many authors
The Contract class acts as the join table that stores the relationship, including details like date and royalties

## Structure

The project contains three main classes:

Author
Book
Contract

All classes are contained in a single file:
many_to_many.py

## Relationships

This is a many-to-many relationship:

Author ↔ Contract ↔ Book
Authors are linked to Books through Contracts
Contracts store extra information (date, royalties)

### Book Class

#### Attributes:

title (str)
all (class list of all Book instances)

#### Methods:

contracts() → returns all contracts linked to this book
authors() → returns all authors associated with the book

## Author Class

#### Attributes:

name (str)
all (class list of all Author instances)

#### Methods:

contracts() → returns all contracts for the author
books() → returns all books linked to the author
sign_contract(book, date, royalties) → creates a new contract between author and book
total_royalties() → returns total royalties earned from all contracts

## Contract Class

#### Attributes: 

author (Author instance)
book (Book instance)
date (str)
royalties (int)
all (class list of all Contract instances)

#### Validations:

Each attribute is strictly validated:

author must be an Author instance
book must be a Book instance
date must be a string
royalties must be an integer

### Class Methods:

contracts_by_date(date) → returns all contracts matching a specific date

## Example Usage

from many_to_many import Author, Book, Contract

# Create instances
author1 = Author("Jane Doe")
book1 = Book("Python Mastery")

# Create contract
contract1 = author1.sign_contract(book1, "01/01/2026", 50000)

# Access relationships
print(author1.books())        # [book1]
print(book1.authors())        # [author1]
print(author1.contracts())    # [contract1]

# Total royalties
print(author1.total_royalties())  # 50000

# Filter contracts by date
print(Contract.contracts_by_date("01/01/2026"))

## Testing

This project is designed to pass automated tests covering:

Class initialization
Relationship correctness
Data validation
Many-to-many linking logic
Aggregation of royalties
Filtering contracts by date

#### Run tests with:

pytest

### Display Image

Screenshot 2026-06-11 001459.png

## Key Concepts Practiced

Object-Oriented Programming (OOP)
Many-to-many relationships
Class-level data tracking
Data validation using properties
Association through a join model