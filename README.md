# Many-to-Many Relationship: Books, Authors & Contracts
## Overview

In this lab, we implement a many-to-many relationship in Python between Author and Book using an intermediary Contract class.

- An author can have many Books

- A book can have many Authors

- A Contract connects one Author to one Book

This models real-world publishing agreements where multiple authors may collaborate on a book and authors may publish multiple books.

### Relationship Structure

This lab demonstrates a classic many-to-many structure:

Author  ←→  Contract  ←→  Book


The Contract class acts as a bridge (similar to a join table in databases).

## Classes & Responsibilities
### Book Class
- Attributes

title (string)

all (class-level list tracking all Book instances)

- Methods

contracts()
Returns a list of Contract objects associated with this book.

authors()
Returns a list of Author objects associated with this book via the Contract class.

- Implementation Logic

Book does not directly store authors. Instead, it:

Looks through Contract.all;

Finds contracts where contract.book == self;

Extracts the related authors;

### Author Class
- Attributes

name (string)

all (class-level list tracking all Author instances)

- Methods

contracts()
Returns all Contract objects linked to this author.

books()
Returns all Book objects associated with this author via Contract.

This method enables navigation from Author → Contract → Book.

sign_contract(book, date, royalties)
Creates and returns a new Contract object connecting the author and the specified book.

total_royalties()
Returns the sum of royalties from all contracts belonging to the author.

- Important Note

The method name must be:

sign_contract


Singular — to match the test requirements.

### Contract Class
- Attributes

author (must be an Author instance)

book (must be a Book instance)

date (string)

royalties (integer)

all (class-level list tracking all Contract instances)

- Property Validation

Each attribute is validated using @property and setters to ensure:

author is an instance of Author

book is an instance of Book

date is a string

royalties is an integer

Invalid assignments raise TypeError.

- Class Methods

contracts_by_date(date)
Returns all contracts matching the given date.

## Key Concepts Demonstrated
1. Many-to-Many Relationships

Instead of storing lists directly inside Author or Book, we use a separate Contract class to manage connections.

This mirrors how relational databases handle many-to-many relationships using join tables.

2. Class-Level Tracking

Each class maintains a class attribute all to track all created instances.

This enables:

- Relationship queries

- Aggregation

- Filtering

- Analytics

3. Data Integrity via Properties

The Contract class uses property setters to enforce type validation.

Important pattern:

Inside __init__, attributes are assigned using:

self.author = author
self.book = book


This ensures the setter runs and validation is applied.

## Final Outcome
The system successfully models a fully functional many-to-many relationship with validation, aggregation, and query capabilities.