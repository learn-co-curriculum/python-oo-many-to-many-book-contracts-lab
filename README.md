# Book and Author Contracts

A small Python object model for representing authors, books, and the contracts
that connect them. Authors and books have a many-to-many relationship through
contracts; each contract records its date and royalty amount.

## Relationship model

![Diagram of the many-to-many relationship between authors and books through contracts](docs/book-author-contracts.svg)

This is a headless Python library, so the diagram illustrates the model rather
than showing a graphical application screen.

## Usage

```python
from many_to_many import Author, Book, Contract

author = Author("Octavia Butler")
book = Book("Kindred")
contract = author.sign_contracts(book, "01/01/2001", 50000)

assert author.books() == [book]
assert book.authors() == [author]
assert author.total_royalties() == 50000
assert Contract.contracts_by_date("01/01/2001") == [contract]
```

`Book` and `Author` instances are tracked in their respective `all` lists, and
`Contract` instances are tracked in `Contract.all`. Contracts validate their
author, book, date, and royalty values when assigned. The singular
`Author.sign_contract` method is also available.

## Run the tests

```sh
pytest
```
