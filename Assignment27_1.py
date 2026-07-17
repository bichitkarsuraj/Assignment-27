class BookStore:
    NoOfBooks = 0

    def __init__(self,book_name,author):
        BookStore.NoOfBooks += 1
        self.Name = book_name
        self.Author = author

    def display(self):
        print(f"{self.Name} is written by {self.Author}.No of books: {self.NoOfBooks}")

def main():
    
    obj1 = BookStore("Linux Sytem Programming","Robert Love")
    obj1.display()

    obj2 = BookStore("C Programming","Dennis Ritchie")
    obj2.display()

if __name__ == "__main__":
    main()