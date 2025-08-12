
class Book:
  def __init__(self , title , auther):
    self.title = title
    self.auther = auther


class Library:
  def __init__(self):
    self.books = []


  def add_books(self , book):
    self.books.append(book)

  def lend_books(self , book_title):
    for book in self.books:
      if book.title == book_title:
        self.books.remove(book)
        return book
      return None

  def show_books(self):
    if not self.books:
      print("This book is not available")
    else:
      print("Availabe books")
      for book in self.books:
        print(f"'{book.title}' by {book.auther}")

class Member:
  def __init__(self , name):
    self.name = name
    self.borrowed_books = []


  def borrow_books(self , library , book_title):
    book = library.lend_books(book_title)
    if book:
      self.borrowed_books.append(book)
      print(f"{self.name} borrowed '{book_title}'")
    else:
      print(f"{book_title} not available")


  def return_books(self , library , book_title):
    for book in self.borrowed_books:
      if book.title == book_title:
        self.borrowed_books.remove(book)
        library.add_books(book)
        print(f"{self.name} returned '{book_title}'")
        return
      print(f"{self.name} does not have {book_title}")

# Example usage
lib = Library()
lib.add_books(Book("The power of alamanak" , "Robbit Sharma"))
lib.add_books(Book("Think and Grow Rich" , "Napoliens Hill"))
mem = Member("Tuba Hasnat")
lib.show_books()
print('.............................')

mem.borrow_books(lib , "The power of alamanak" )
print('.............................')
lib.show_books()
print('.............................')
mem.return_books(lib , "The power of alamanak" )
print('.............................')
lib.show_books()