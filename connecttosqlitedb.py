import sqlite3

database='database.sqlite'

conn = sqlite3.connect(database)
print("Opened data successfuly!")

import pandas as pd

tables=pd.read_sql("""SELECT * FROM sqlite_master WHERE type='table';""",conn)

print(tables)

conn.execute("""CREATE TABLE IF NOT EXISTS Student( Name TEXT, Age INTEGER, Course TEXT, Marks INTEGER);""")

conn.commit()

print("Student table created successfuly")

conn.execute("""INSERT INTO Student(Name,Age,Course,Marks) 
VALUES
('Alex',14,'EDEXEL',90),
('Michael',14,'CDEF',75),
('Bob',16,'ABCD',34),
('Ambika',25,'EDEXEL',85);""")

conn.commit()

print("Records inserted successfully")

df=pd.read_sql("SELECT * FROM Student;",conn)
print(df)