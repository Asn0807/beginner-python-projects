library = {
    "python101": "Available",
    "datascience": "Available",
    "algorithms": "Available",
}

borrowed_books = set()

while True:
    print()
    print("1 - Add Book")
    print("2 - Borrow Book")
    print("3 - Return Book")
    print("4 - View All Books")
    print("5 - Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        title = input ("Book name to add: ").strip().lower()
        if title not in library:
            print("this book does not exist in the library.")
        elif library[title] == "Borrowed":
            print("This book already borrowed.")
        else:
            library[title] = ""
            print("Book added:", title)
    elif choice == "2":
        title = input("Book name to borrow: ").strip().lower()
        if title not in library:
            print("This book does not exist in the library.")
        elif library[title] == "Borrowed":
            print("This book is already borrowed.")
        else:
            library[title] = "Borrowed"
            borrowed_books.add(title)
            print("Your borrowed:", title)

    elif choice == "3":
        title = input("Book name to return: ").strip().lower()
        if title not in library:
            print("This book does not exist in the library.")
        elif library[title] == "Available":
            print("This book is not borrowed.")
        else:
            library[title] = "Available"
            borrowed_books.remove(title)
            print("Your returned:", title)

    elif choice == "4":
        print()
        print("Aall Books:")
        for title, status in library.items():
            print(f"{title}: {status}") 
        total = len(library)
        borrowed_count = len(borrowed_books)
        available_count = total - borrowed_count
        print()
        print("Total books:", total)
        print("Borrowed books:", borrowed_count)
        print("Available books:", available_count)

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Please enter a number from 1 to 5.")