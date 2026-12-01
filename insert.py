import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="strangerthings",
    database="company_db"
)

cursor = connection.cursor()

query = """
INSERT INTO employees (name, age, department, salary)
VALUES (%s, %s, %s, %s)
"""

values = ("Rahul", 22, "IT", 35000)

cursor.execute(query, values)

connection.commit()

print("Employee added successfully!")

connection.close()