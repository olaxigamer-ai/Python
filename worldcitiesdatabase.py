import sqlite3
import pandas as pd

conn=sqlite3.connect('cities.db')

conn.execute("""DROP TABLE IF EXISTS City;""")

conn.execute("""CREATE TABLE IF NOT EXISTS City(
City_ID INTEGER PRIMARY KEY,
City_Name TEXT NOT NULL UNIQUE,
Country TEXT NOT NULL,
Population INTEGER,
Is_Capital TEXT DEFAULT 'No'
);""")

conn.commit()

print("Table created successfuly!")

conn.execute("""INSERT INTO City VALUES (1, 'Tokyo', 'Japan', 13960000, 'Yes');""")
conn.execute("""INSERT INTO City VALUES (2, 'Nairobi', 'Kenya', 4397000, 'Yes');""")
conn.execute("INSERT INTO City VALUES (3, 'Mumbai', 'India', 20667656, 'No');")
conn.execute("INSERT INTO City VALUES (4, 'Sao Paulo', 'Brazil', 12325232, 'No');")
conn.execute("INSERT INTO City VALUES (5, 'London', 'UK', 9541000, 'Yes');")
conn.execute("INSERT INTO City (City_Id, City_Name, Country) VALUES (6, 'Sydney', 'Australia');")

conn.commit()

table=pd.read_sql("""SELECT * FROM City;""",conn)
print(table)

print("\n---Testing primary key---")

try:
    conn.execute("""INSERT INTO City VALUES (1, 'Cairo', 'Egypt', 21323000, 'Yes');""")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected:",e)
    print("City_ID 1 already belongs to Tokyo -- Primary key must be unique.")

print("\n---Testing NOT NULL---")

try:
    conn.execute("""INSERT INTO City VALUES (7, 'Berlin', NULL, 3645000, 'Yes');""")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected:",e)
    print("Country is NOT NULL -- every row must provide a country value.")

print("\n---Testing UNIQUE---")

try:
    conn.execute("""INSERT INTO City VALUES (8, 'Tokyo', 'Japan', 99999, 'No');""")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected:",e)
    print("City_Name is UNIQUE -- Tokyo has already been used.")

print("\n---Default value check for sydney---")
sydney=pd.read_sql("""SELECT City_ID, City_Name, Country, Is_Capital FROM City WHERE City_Name=="Sydney";""",conn)
print(sydney)
print("Is_Capital was not given-- Default given NO")

print("\n---NULL in the population coloumn---")
all_cities=pd.read_sql("""SELECT City_Name, Country, Population FROM City WHERE Population IS NULL;""",conn)
print(all_cities)

missing=pd.read_sql("""SELECT City_Name FROM City where Population IS NULL;""",conn)
print("Cities with no population data: ")
print(missing)

has_data=pd.read_sql("""SELECT City_Name, Population FROM City WHERE Population IS NOT NULL""",conn)
print("Cities with population data:")
print(has_data)

conn.close()


