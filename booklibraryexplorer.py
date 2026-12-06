import sqlite3
import pandas as pd

conn=sqlite3.connect(':memory:')

conn.execute("""CREATE TABLE author(
Author_ID INTEGER PRIMARY KEY,
Author_Name TEXT NOT NULL UNIQUE
);""")

conn.execute("""CREATE TABLE book(
Book_ID INTEGER PRIMARY KEY,
Book_Title TEXT NOT NULL,
Author_ID INTEGER
);""")

conn.executemany("INSERT INTO author VALUES (?, ?)", [
(1, 'Roald Dahl'),
(2, 'J.K. Rowling'),
(3, 'Rick Riordan'),
(4, 'Jeff Kinney'),
(5, 'Dav Pilkey'),
(6, 'Lemony Snicket'),
])

conn.executemany("INSERT INTO book VALUES (?, ?, ?)", [
(1, 'Charlie and the Chocolate Factory', 1),
(2, 'James and the Giant Peach', 1),
(3, 'Harry Potter and the Philosophers Stone', 2),
(4, 'Harry Potter and the Chamber of Secrets', 2),
(5, 'The Lightning Thief', 3),
(6, 'The Sea of Monsters', 3),
(7, 'Diary of a Wimpy Kid', 4),
])

conn.commit()
author=pd.read_sql("""SELECT * FROM author;""",conn)
book=pd.read_sql("""SELECT * FROM book;""",conn)
print("Author table :")
print(author)
print()
print("Book table :")
print(book)
print()

#inner join
inner=pd.read_sql("SELECT author.Author_Name, book.Book_Title "
                  "FROM author INNER JOIN book ON author.Author_ID = book.Author_ID", conn)
print("Inner join: The authors matched with their books:")
print(inner)
print()

#left join
left=pd.read_sql(
    "SELECT author.Author_Name, book.Book_Title "
    "FROM author LEFT JOIN book ON author.Author_ID = book.Author_ID", conn)
print("Left Join: all authors- null where no book found:")
print(left)
print()

#cross join
cross=pd.read_sql(
    "SELECT author.Author_Name, book.Book_Title "
    "FROM author CROSS JOIN book WHERE author.Author_ID <=2", conn)
print("CROSS JOIN: ")
print(cross)
print()


union = pd.read_sql(

"SELECT author_name AS name, 'Author' AS type FROM author "

"UNION "

"SELECT book_title AS name, 'Book' AS type FROM book",

conn

)

print("UNION - all author names and book titles combined:")

print(union)