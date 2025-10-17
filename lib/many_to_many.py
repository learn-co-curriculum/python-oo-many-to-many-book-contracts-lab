class Author:
    pass


# lib/many_to_many.py

class Book:
    all = []

    def __init__(self, title):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Book.title must be a non-empty string")
        self._title = title.strip()
        Book.all.append(self)

    @property
    def title(self):
        return self._title

    def __repr__(self):
        return f"Book({self.title!r})"

    def contracts(self):
        # works once Contract is defined below
        return [c for c in Contract.all if c.book is self]

    def authors(self):
        seen = set()
        result = []
        for c in self.contracts():
            if id(c.author) not in seen:
                seen.add(id(c.author))
                result.append(c.author)
        return result


class Contract:
    pass