# ==========================
# PART 1: SET OPERATIONS
# ==========================

print("=== SET OPERATIONS ===")

# Original list with duplicate values
numbers = [1, 2, 3, 4, 2, 3, 5, 6, 1]

# Create a set of unique numbers
unique_numbers = set(numbers)

print("Original List:", numbers)
print("Unique Set:", unique_numbers)

# Add new elements
unique_numbers.add(7)
unique_numbers.add(8)

print("\nAfter Adding 7 and 8:")
print(unique_numbers)

# Remove an element
unique_numbers.remove(3)

print("\nAfter Removing 3:")
print(unique_numbers)

# Another set for operations
another_set = {5, 6, 7, 8, 9, 10}

print("\nAnother Set:", another_set)

# Union
print("\nUnion:")
print(unique_numbers.union(another_set))

# Intersection
print("\nIntersection:")
print(unique_numbers.intersection(another_set))

# Difference
print("\nDifference (unique_numbers - another_set):")
print(unique_numbers.difference(another_set))


# ==========================
# PART 2: LIBRARY SYSTEM
# ==========================

print("\n\n=== LIBRARY MANAGEMENT SYSTEM ===")

library = {}


def add_book(title, author, year, genre):
    """Add a new book to the library."""
    library[title] = {
        "Author": author,
        "Year": year,
        "Genre": genre
    }
    print(f"Book '{title}' added successfully.")


def remove_book(title):
    """Remove a book from the library."""
    if title in library:
        del library[title]
        print(f"Book '{title}' removed successfully.")
    else:
        print(f"Book '{title}' not found.")


def search_by_title(title):
    """Search for a book by title."""
    if title in library:
        return {title: library[title]}
    return {}


def search_by_author(author):
    """Search for books by author."""
    return {
        title: details
        for title, details in library.items()
        if details["Author"].lower() == author.lower()
    }


def search_by_genre(genre):
    """Search for books by genre."""
    return {
        title: details
        for title, details in library.items()
        if details["Genre"].lower() == genre.lower()
    }


def display_books(sort_by="title"):
    """Display all books sorted by title or author."""
    if not library:
        print("Library is empty.")
        return

    if sort_by.lower() == "author":
        sorted_books = sorted(
            library.items(),
            key=lambda item: item[1]["Author"]
        )
    else:
        sorted_books = sorted(library.items())

    print(f"\nBooks Sorted by {sort_by.title()}:")
    print("-" * 50)

    for title, details in sorted_books:
        print(f"Title : {title}")
        print(f"Author: {details['Author']}")
        print(f"Year  : {details['Year']}")
        print(f"Genre : {details['Genre']}")
        print("-" * 50)


# ==========================
# TESTING THE LIBRARY SYSTEM
# ==========================

add_book("Python Programming", "John Smith", 2021, "Technology")
add_book("Data Structures", "Alice Brown", 2019, "Education")
add_book("Machine Learning Basics", "John Smith", 2023, "Technology")
add_book("Mystery Island", "Emma Wilson", 2018, "Fiction")

# Display all books sorted by title
display_books("title")

# Display all books sorted by author
display_books("author")

# Search by title
print("\nSearch by Title:")
print(search_by_title("Python Programming"))

# Search by author
print("\nSearch by Author (John Smith):")
print(search_by_author("John Smith"))

# Search by genre
print("\nSearch by Genre (Technology):")
print(search_by_genre("Technology"))

# Remove a book
remove_book("Mystery Island")

# Display updated library
display_books("title")