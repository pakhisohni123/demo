import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="strangerthings",
    database="company_db"
)

cursor = connection.cursor()

cursor.execute("SELECT * FROM employees")

records = cursor.fetchall()

for employee in records:
    print(employee)

connection.close()

