# import mysql.connector

# mydb = mysql.connector.connect(
#     host="localhost",
#     port=3306,
#     user="root",
#     password="lekhaanusri@04",
#     database="python_db"
# )

# print("MySQL Connected Successfully!")


# cursor = mydb.cursor()

# cursor.execute("""
# CREATE TABLE students (
#     id INT AUTO_INCREMENT PRIMARY KEY,
#     name VARCHAR(50),
#     age INT,
#     course VARCHAR(50)
# )
# """)

# print("Students table created successfully!")

# cursor.close()
# mydb.close()

# import mysql.connector

# mydb = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="lekhaanusri@04",
#     database="python_db"
# )

# cursor = mydb.cursor()

# sql = "INSERT INTO students (name, age, course) VALUES (%s, %s, %s)"

# values = ("Anu", 22, "Data Analytics")

# cursor.execute(sql, values)

# mydb.commit()

# print("Student record inserted successfully!")

# cursor.close()
# mydb.close()

import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="lekhaanusri@04",
    database="python_db"
)

cursor = mydb.cursor()

cursor.execute("SELECT * FROM students")

records = cursor.fetchall()

print("Student Records:")

for row in records:
    print(row)

cursor.close()
mydb.close()