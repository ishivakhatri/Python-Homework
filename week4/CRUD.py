import sqlite3

# Connect to the students database.
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Check whether students table exists
cursor.execute("""
    SELECT name FROM sqlite_master
    WHERE type = 'table' AND name = 'student_info'
""")

table = cursor.fetchone()

if table is None:
    # Create students table if it doesn't exist
    cursor.execute("""
        CREATE TABLE student_info (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            address TEXT NOT NULL,
            age INTEGER NOT NULL
        )
    """)
    conn.commit()
    print("Students table created successfully!")

else:
    print("Students table already exists!")



#add a new student to the database
def add_student():
    #input name, address, and age of the student
    name = input("Enter the student's name: ")
    address = input("Enter the student's address: ")
    age = int(input("Enter the student's age: "))

    cursor.execute(
        """
        INSERT INTO student_info (name, address, age)
        VALUES (?, ?, ?)
        """,
        (name, address, age)
    )
    conn.commit()
    print(f"Student {name} added successfully.")

# list all students in the database
def view_students():
    cursor.execute("SELECT * FROM student_info")
    students = cursor.fetchall()
    if not students:
        print("No students found.")
    else:
        for student in students:
            print(f"ID: {student[0]}, Name: {student[1]}, Address: {student[2]}, Age: {student[3]}")
    

#edit a student's information in the database
def edit_student():
    student_id = int(input("Enter the ID of the student to edit: "))
    cursor.execute("SELECT * FROM student_info WHERE id = ?", (student_id,))
    student = cursor.fetchone()
    if student:
        print(f"current Name: {student[1]}, Address: {student[2]}, Age: {student[3]}")
        name_input = input("Enter the new name (leave blank to keep current): ")
        address_input = input("Enter the new address (leave blank to keep current): ")
        age_input = input("Enter the new age (leave blank to keep current): ")
        name = name_input if name_input else student[1]
        address = address_input if address_input else student[2]
        age = int(age_input) if age_input else student[3]

        cursor.execute(
            """
            UPDATE student_info
            SET name = ?, address = ?, age = ?
            WHERE id = ?
            """,
            (name, address, age, student_id)
        )
        conn.commit()
        print(f"Student {student_id} updated successfully.")
    else:
        print("Student not found.")



#delete a student from the database
def delete_student():
    student_id = int(input("Enter the ID of the student to delete: "))
    cursor.execute("SELECT * FROM student_info WHERE id = ?", (student_id,))
    student = cursor.fetchone()
    if student:
        cursor.execute("DELETE FROM student_info WHERE id = ?", (student_id,))
        conn.commit()
        print(f"Student {student_id} deleted successfully.")
    else:
        print("Student not found.")



#search for a student in the database
def search_student():
    search_term = input("Enter the name or address to search for: ")
    cursor.execute(
        """
        SELECT * FROM student_info
        WHERE name LIKE ? OR address LIKE ? or age LIKE ? or id LIKE ?
        """,
        (f"%{search_term}%", f"%{search_term}%", f"%{search_term}%", f"%{search_term}%")
    )
    students = cursor.fetchall()
    if not students:
        print("No students found.")
    else:
        for student in students:
            print(f"ID: {student[0]}, Name: {student[1]}, Address: {student[2]}, Age: {student[3]}")



print("Welcome to the Student Management System!")

#use switch case to handle user input
while True:
    choice = input("Enter your choice:   \n   1. Add Student\n   2. View Students\n   3. Edit Student\n   4. Delete Student\n   5. Search Students\n   6. Exit\n")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        edit_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        search_student()
    elif choice == "6":
        print("Exiting the Student Management System. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")

conn.close()