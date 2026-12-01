import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="strangerthings"
)

cursor = connection.cursor()

# Create database
cursor.execute("CREATE DATABASE company_db")

print("Database created successfully!")

cursor.close()
connection.close()