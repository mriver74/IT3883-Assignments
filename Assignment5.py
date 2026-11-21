# Program Name: Assignment5.py
# Course: IT3883/Section 01
# Student Name: Jack Rivers
# Assignment Number: Lab#5
# Due Date: 10/20/2026
# Purpose: The program takes an average list of temperatures from a file, creates a database, inserts all relevant
# information, then displays the average temperature of Sunday and Thursday.
# No external library used, other than sqLite.

import sqlite3

# create database and table
conn = sqlite3.connect("temp.db")
cursor = conn.cursor()
cursor.execute("DROP TABLE IF EXISTS temp")
cursor.execute("""
CREATE TABLE temp (
    ID INTEGER PRIMARY KEY,
    day TEXT,
    temp_value REAL
)
""")

# Read file and insert data
file = open("/Users/jackrivers/Downloads/Assignment5input.txt", "r")
for line in file:
    data = line.split()
    day = data[0]
    temperature = float(data[1])
    cursor.execute(
        "INSERT INTO temp (day, temp_value) VALUES (?, ?)",
        (day, temperature)
    )
file.close()
conn.commit()

# calculate sunday avg.
cursor.execute("""
SELECT AVG(temp_value)
FROM temp
WHERE day = 'Sunday'
""")
print("Sunday Average:", cursor.fetchone()[0])

# calculate thursday avg.
cursor.execute("""
SELECT AVG(temp_value)
FROM temp
WHERE day = 'Thursday'
""")
print("Thursday Average:", cursor.fetchone()[0])

# close
conn.close()
