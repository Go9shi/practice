from datetime import datetime
from abc import ABC, abstractmethod


class Printable(ABC):
    @abstractmethod
    def print_info(self):
        pass





class Book(Printable):
    def __init__(self, title, author, year) -> None:
        self.title = title
        self.author = author
        self.year = year
    
    def info(self):
        return f'год {self.year}, название {self.title}, автор {self.author}'
    
    def __str__(self):
        return self.info()
    
    def __eq__(self, other):
        return isinstance(other, Book) and self.title == other.title
    
    @property
    def age(self):
        return datetime.now().year - self.year
    
    @age.setter
    def age(self, value):
        self.year = datetime.now().year - value
    
    @classmethod
    def from_string(cls, data):
        title, author, year = data.split(';')
        return cls(title, author, int(year))
    
    def print_info(self):
        print(self.info())


class Ebook(Book):
    def __init__(self, title, author, year) -> None:
        super().__init__(title, author, year)
        self.format = 'E'
    
    def info(self):
        return f'год {self.year}, название {self.title}, автор {self.author}, формат {self.format}'
    

r = (datetime.now().year)
test = Ebook('efes', 'efs', 1984)
pey = Book('ertg', 'wda', 1233)
print(test)
print(test == pey)
print(test.age)
test.age = 8
print(test.age)

book_s = Book.from_string('нэйм;аутхо;456')
print(book_s)
book_s.print_info()