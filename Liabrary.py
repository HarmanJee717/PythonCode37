
# My Library Book Organiser (ACP starter, DSCM2L1). Python 3 standard library only.

# (given) A: the books on the class library shelf today.
books = ["Matilda", "The Jungle Book", "Charlotte's Web", "Holes"]

# TODO 1: Add Wonder, remove The Jungle Book, and sort A to Z.
books.append("Wonder")

if "The Jungle Book" in books:
    books.remove("The Jungle Book")

books.sort()

print("Books:", len(books), books)
print("First:", books[0], "| Last:", books[-1])

# (given) C: shelf codes in the same order as the sorted list.
shelves = ["C1", "H2", "M1", "W3"]

# TODO 2: Create a dictionary mapping books to shelf codes.
shelf_of = dict(zip(books, shelves))

print("Shelf map:", shelf_of)


def where_is(book):
    """Return the shelf code, or a message if the library does not have the book."""

    # TODO 3: Return the shelf code or a default message.
    return shelf_of.get(book, "Not in this library")


# (given) D
for title in ["Holes", "Dune"]:
    print(title, "->", where_is(title))


# (given) E
librarian = {"name": "Ms. Paula", "desk": "Front"}

# TODO 4: Update the desk and add the number of books today.
librarian["desk"] = "Reading Room"
librarian["books_today"] = len(books)

print("Librarian:", librarian)
Main.(main_)
