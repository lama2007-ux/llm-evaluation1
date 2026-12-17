
import sqlite3

def create_database():

    conn = sqlite3.connect("data/students.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Students (
            Student_ID INTEGER PRIMARY KEY,
            Name TEXT,
            Department TEXT,
            Marks INTEGER
        )
    """)

    students = [
        (1, "Aisha", "Computer", 85),
        (2, "Rahul", "IT", 72),
        (3, "Neha", "Computer", 91),
        (4, "Arjun", "Mechanical", 65),
        (5, "Sara", "IT", 88)
    ]

    cursor.executemany("""
        INSERT OR REPLACE INTO Students
        VALUES (?, ?, ?, ?)
    """, students)

    conn.commit()
    conn.close()

    print("Database created successfully!")

create_database()
