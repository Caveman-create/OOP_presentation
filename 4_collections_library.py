# OBJECT COLLECTIONS - Library
# Main idea: A list full of OBJECTS, not just strings

class Book:
    def __init__(self, title, author, genre, isbn):
        self.title = title
        self.author = author
        self.genre = genre
        self.isbn = isbn

    # Makes it print nicely instead of <Book object at...>
    def __repr__(self):
        return f"Book({self.title}, {self.author})"

# MAIN: This is the Collection - a list of Book OBJECTS
library = [
    Book("1984", "George Orwell", "Dystopian", "9780451524935"),
    Book("To Kill a Mockingbird", "Harper Lee", "Fiction", "9780061120084"),
    Book("The Great Gatsby", "F. Scott Fitzgerald", "Classic", "9780743273565"),
    Book("Brave New World", "Aldous Huxley", "Dystopian", "9780060850524")
]

# MAIN 1: FILTER - Get only Dystopian books
dystopian_books = [book for book in library if book.genre == "Dystopian"]
print(dystopian_books)

# MAIN 2: SORT - Sort by title using a tiny callback (lambda)
library.sort(key=lambda book: book.title)
print(library)

# MAIN 3: LOOKUP - Find by ISBN using a dictionary
book_index = {book.isbn: book for book in library}
print(book_index["9780061120084"])