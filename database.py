import sqlite3

# Connect to the patient database
conn = sqlite3.connect("patients.db")
cursor = conn.cursor()

# Add remarks column to store AI health predictions
cursor.execute("""
ALTER TABLE patients
ADD COLUMN remarks TEXT
""")

# Save changes and close database connection
conn.commit()
conn.close()

print("Remarks column added!")
