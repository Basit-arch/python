(',,,,,,,,,,,,,,,,,LIBRARY BOOK RECORD SYSTEM,,,,,,,,,,,,,,')

# 1. Create a list of 3 book titles
book_titles = ["Maths", "Science", "English"]

# 2. Create separate dictionaries for each book
BOOK1={
    "Title":"maths",
    "author":"R.sharma",
    "price": 450,
    "availability": "available"
}

BOOK2={
    "Title":"Science",
    "author": "S.chand",
    "price": 400,
    "availability": "available"
 }

BOOK3={
    "Title":"English",
    "author":"wren and Martin",
    "price": 250,
    "availability": "not available"
} 

# 3. Display complete list of book titles
print("All book titles:")
print(book_titles)

# 4. Display title and author of one book
print("Book Title:")
print(BOOK1["Title"])
print("Book Author:")
print(BOOK1["author"])

# 5. Display price using get()
print("price of maths:")
print(BOOK1.get("price"))
