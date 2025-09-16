import sqlite3

connection = sqlite3.connect("student.db")

# create a cursor obj to insert rec, create table
cursor = connection.cursor()

# create table
table_info = """
create table STUDENT(NAME VARCHAR(25),CLASS VARCHAR(25),
SECTION VARCHAR(25), MARKS INT)
"""

cursor.execute(table_info)

cursor.execute('''Insert Into STUDENT values('Deep','Data Science','A',90)''')
cursor.execute('''Insert Into STUDENT values('Krish','Data Science','F',9)''')
cursor.execute('''Insert Into STUDENT values('Pank','Devops','A',84)''')
cursor.execute('''Insert Into STUDENT values('Abhya','Data Science','A',80)''')
cursor.execute('''Insert Into STUDENT values('Shubhya','Devops','B',78)''')

print("the inserted all records are")
data = cursor.execute('''Select * from STUDENT''')
for row in data:
    print(row)

connection.commit()
connection.close()
