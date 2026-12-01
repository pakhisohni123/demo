import mysql.connector

# Connect to MySQL Server
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="strangerthings",
    port=3306
)

if connection.is_connected():
    print("Successfully connected to MySQL!")

connection.close()
