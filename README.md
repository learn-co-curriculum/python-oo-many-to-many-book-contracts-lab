# Many-to-Many Relationship Lab

## Overview
This project models a many-to-many relationship between Authors and Books using a Contract class.

## Features
- Authors can have multiple books
- Books can have multiple authors
- Contracts link authors and books with royalties and dates

## Classes
- Author
- Book
- Contract

## Example Usage
```python
a1 = Author("Alice")
b1 = Book("Python 101")
a1.sign_contracts(b1, "2024-01-01", 500)