# Book and Author Contracts

A small Python model for tracking the many-to-many relationship between books and
authors. Each `Contract` links one author to one book and records the signing date
and royalties. Authors and books can each have multiple contracts.

## Requirements

- Python 3.8 or later
- Pipenv

## Setup and Tests

Install the locked dependencies and run the test suite from this directory:

```bash
pipenv sync
pipenv run pytest
```

## Usage

```python
from lib.many_to_many import Author, Book, Contract

author = Author("Ursula Le Guin")
book = Book("A Wizard of Earthsea")
contract = author.sign_contract(book, "01/01/2001", 40000)

assert book.authors() == [author]
assert author.books() == [book]
assert author.total_royalties() == 40000
assert Contract.contracts_by_date("01/01/2001") == [contract]
```

`Book.all`, `Author.all`, and `Contract.all` track instances created in the
current process. Contract properties validate their values when assigned.
