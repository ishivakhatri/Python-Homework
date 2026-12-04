# Exercise 3: Simple Book Management System

# Write a program to help users manage their personal book collection. The program should allow the user to add, remove, and search for books.
# Requirements
# 1. User Input: The user will input commands like:
#    - "ADD title, author"
#    - "REMOVE title"
#    - "SEARCH title"
#    Example:
#    ADD The Great Gatsby, F. Scott Fitzgerald
# 2. Book List: The program should maintain a list of books, where each book is represented by a dictionary containing the book's title and author.
# 3. Adding Books: When adding a book, the program should check to see if the book already exists in the collection.
# 4. Removing Books: When removing a book, the program should verify that the book is in the list.
# 5. Searching for Books: When searching for a book:
#    - If found, display "Book found: title by author".
#    - If not found, display "Book not found".
# 6. Error Handling: If the user enters an incorrect command format, the program should display:



books = []


# Add book function
def add_book(title, author):

    for book in books:
        if book["title"] == title:
            print("Book already exists.")
            return

    books.append({"title": title, "author": author})
    print("Book added successfully.")


# Remove book function
def remove_book(title):

    for book in books:
        if book["title"] == title:
            books.remove(book)
            print("Book removed successfully.")
            return

    print("Book not found.")


# Search book function
def search_book(title):

    for book in books:
        if book["title"] == title:
            print("Book found:", book["title"], "by", book["author"])
            return

    print("Book not found.")


# Main program
while True:

    command = input("\nEnter command: ")

    if command.startswith("ADD "):

        details = command[4:].split(",")

        if len(details) == 2:
            title = details[0].strip()
            author = details[1].strip()

            if title and author:
                add_book(title, author)
            else:
                print("Invalid input.")

        else:
            print("Invalid input. Use ADD title, author.")

    elif command.startswith("REMOVE "):

        title = command[7:].strip()

        if title:
            remove_book(title)
        else:
            print("Invalid input.")

    elif command.startswith("SEARCH "):

        title = command[7:].strip()

        if title:
            search_book(title)
        else:
            print("Invalid input.")

    elif command == "EXIT":

        print("Goodbye!")
        break

    else:
        print("Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author.")