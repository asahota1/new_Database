import sqlite3
import csv
import os

if os.path.exists("hospital_db.db"):
    os.remove("hospital_db.db")
    print("\nold database file removed.")
else:
    print("\nDatabase file does not exist.")

conn = sqlite3.connect("hospital_db.db")
cursor = conn.cursor()

with open("create.sql", "r") as f:
    conn.executescript(f.read())
print("Tables created!")

tables = ["Doctor", "Nurse", "Receptionist", "Room", "Insurance", "Patient"]
for table in tables:
    cursor.execute(f"DELETE FROM {table}")
    with open(f"{table}.csv", "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            columns = ", ".join(row.keys())
            placeholders = ", ".join(["?"] * len(row))
            values = list(row.values())
            cursor.execute(f"INSERT INTO {table} ({columns}) VALUES ({placeholders})", values)
    print(f"Loaded {table}")

conn.commit()

print("\n--- Doctor Table ---")
for row in cursor.execute("SELECT * FROM Doctor"):
    print(row)

print("\n--- Nurse Table ---")
for row in cursor.execute("SELECT * FROM Nurse"):
    print(row)

print("\n--- Receptionist Table ---")
for row in cursor.execute("SELECT * FROM Receptionist"):
    print(row)

print("\n--- Room Table ---")
for row in cursor.execute("SELECT * FROM Room"):
    print(row)

print("\n--- Insurance Table ---")
for row in cursor.execute("SELECT * FROM Insurance"):
    print(row)

print("\n--- Patient Table ---")
for row in cursor.execute("SELECT * FROM Patient"):
    print(row)

print("\n--- Patient JOIN ---")
for row in cursor.execute("""
    SELECT p.NAME, d.Name as Doctor, n.Name as Nurse, r.Room_Number, i.Provider_Name
    FROM Patient p
    JOIN Doctor d ON p.DOCTOR_ID = d.Doctor_ID
    JOIN Nurse n ON p.NURSE_ID = n.Nurse_ID
    JOIN Room r ON p.ROOM_NUMBER = r.Room_Number
    JOIN Insurance i ON p.INSURANCE_ID = i.Insurance_ID
"""):
    print(row)

conn.close()