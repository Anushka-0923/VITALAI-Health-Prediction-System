import sqlite3

# Connect to the database file
conn = sqlite3.connect("patients.db")

# Create a cursor object to execute SQL commands
cursor = conn.cursor()

# Fetch all patient records
cursor.execute("SELECT * FROM patients")
rows = cursor.fetchall()

# Loop through each patient record
for row in rows:
    print(row)

conn.close()