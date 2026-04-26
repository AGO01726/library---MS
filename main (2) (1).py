books = []
issued_books = []
def add_book():
    book_id = int(input("Enter the book id"))
    book_name = input("Enter the book name")
    book = {"id": book_id, "name": book_name}
    books.append(book)
    print("Book added successfully")
def show_book():
    if not books:
        print("No books available")
    else:
        print("Available books:")
        for book in books:
            print(f"ID: {book['id']}, Name: {book['name']}")
def borrow_book():
    id = input("Enter the book id")
    if id in books:
        issued_books.add(id)
        books.remove(id)
        print("Book borrowed successfully")
    else:
        print("Book not available")
def return_book():
    id = input("Enter the id")
    if id in issued_books:
        issued_books.remove(id)
        print("Book is successfully returned")
    else:
        print("Not issued")
    
def library():
    while True:
        print("1.Add book")
        print("2.Show Books")
        print("3.Borrow Books")
        print("4.Return Book")
        print("5.Exit")

        choice = int(input("Enter the book id"))
        if choice == 2:
            add_book()
        elif choice == 2:
            show_book()
        elif choice == 3:
            borrow_book()
        elif choice == 4:
            return_book()
        elif choice == 5:
            print("Thank you")
            break
        else:
            print("Invalid choice")
library()