class Author:
    all = []
    
    def __init__(self, name):
        self.name = name
        Author.all.append(self)
        
    def contracts(self):
        return [c for c in Contract.all if c.author == self]


class Book:
    pass


class Contract:
    pass