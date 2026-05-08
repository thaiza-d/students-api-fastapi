import sqlite3

conn = sqlite3.connect("students.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
create table if not exists student(
               id integer primary key autoincrement,
               name varchar(100),
               course varchar(100),
               age integer)
""")

conn.commit()