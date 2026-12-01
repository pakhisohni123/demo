import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="strangerthings",
    database="company_db"
)

cursor = connection.cursor()

# Create table
cursor.execute("""
CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    department VARCHAR(50),
    salary INT
)
""")

print("Table created successfully!")

cursor.close()
connection.close()