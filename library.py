# Library Management System

import os

FILE_NAME = "library.txt"

# Add Book
def add_book():
    book = input("Enter book name: ")
    with open(FILE_NAME, "a") as file:
        file.write(book + "\n")
    print("✅ Book added successfully!\n")

# View Books
def view_books():
    if not os.path.exists(FILE_NAME):
        print("No books available.\n")
        return
    
    print("\n📚 Available Books:")
    with open(FILE_NAME, "r") as file:
        for book in file:
            print("-", book.strip())
    print()

# Issue Book
def issue_book():
    book_name = input("Enter book name to issue: ")
    
    if not os.path.exists(FILE_NAME):
        print("No books available.\n")
        return

    with open(FILE_NAME, "r") as file:
        books = file.readlines()

    found = False
    with open(FILE_NAME, "w") as file:
        for book in books:
            if book.strip() != book_name:
                file.write(book)
            else:
                found = True

    if found:
        print("📕 Book issued successfully!\n")
    else:
        print("❌ Book not found!\n")

# Return Book
def return_book():
    book = input("Enter book name to return: ")
    with open(FILE_NAME, "a") as file:
        file.write(book + "\n")
    print("📗 Book returned successfully!\n")

# Menu
while True:
    print("==== Library Management System ====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        issue_book()
    elif choice == "4":
        return_book()
    elif choice == "5":
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Try again.\n")