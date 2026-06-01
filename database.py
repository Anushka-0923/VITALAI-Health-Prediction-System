import sqlite3

conn = sqlite3.connect("patients.db")
cursor = conn.cursor()

cursor.execute("""
ALTER TABLE patients
ADD COLUMN remarks TEXT
""")

conn.commit()
conn.close()

print("Remarks column added!")
