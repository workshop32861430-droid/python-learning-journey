# 24th November 2026 (1)
#LIBRARY MANAGEMENT SYSTEM
class Book:
    def __init__(self, book_id, title, author):
        self.ID = book_id
        self.Title = title
        self.Author = author
        self.Status = "Available"
        self.Issued_to = None

library = []

while True:
    print("===== LIBRARY MANAGEMENT =====")
    print("1. Add Book")
    print("2. Display All Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Search Book")
    print("6. Exit")
    print()
    option = input("Enter Your Choice (1-6): ").strip()
    print()

    match option:
        case "1":
            book_id = input("Enter Book ID:")
            title = input("Enter Book Title:")
            author = input("Enter Author Name:")
            library.append(Book(book_id, title, author))
            print("Book Added Successfully!")
            print()

        case "2":
            print("====    BOOK DETAILS    ====")
            if not library:
                print("No books in library.")
                print()
            else:
                for b in library:
                    print(f"Book ID: {b.ID}")
                    print(f"Title: {b.Title}")
                    print(f"Author: {b.Author}")
                    print(f"Status: {b.Status}")
                    print()

        case "3":
            book_id = input("\nEnter Book ID to issue: ")
            found = False
            for i in library:
                if i.ID == book_id:
                    found = True
                    if i.Status == "Available":
                        student = input("\nEnter Student Name:")
                        i.Status = "Issued"
                        i.Issued_to = student
                        print("\nBook Issued Successfully!")
                    else:
                        print("\nBook was already issued.")
                    break
            if not found:
                print("\nBook not found")

        case "4":
            book_id = input("\nEnter Book ID to return:")
            found = False
            for b in library:
                if b.ID == book_id:
                    found = True
                    if b.Status == "Issued":
                        b.Status = "Available"
                        b.Issued_to = None
                        print("\nBook returned successfully!")
                    else:
                        print("\nOOPS! Book was not issued")
                    break
            if not found:
                print("\nBook was not found")

        case "5":
            search = input("\nEnter Book ID or Title to search: ").strip().lower()
            found = False
            for b in library:
                if search == b.ID.lower() or search in b.Title.lower():
                    print(f"\nBook ID: {b.ID} | Title: {b.Title} | Author: {b.Author} | Status: {b.Status}")
                    found = True
            if not found:
                print("\nBook not found")

        case "6":
            print("\nThank you!")
            break

        case _:
            print("\nInvalid choice. Please enter a number from 1 to 6.")



        

        

