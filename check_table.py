import sqlite3

# Connect to the database
conn = sqlite3.connect('/workspace/yhnfosrb.db')
cursor = conn.cursor()

# Get table info
cursor.execute("PRAGMA table_info(users);")
columns = cursor.fetchall()

print("Table 'users' structure:")
print("Column ID | Name | Type | Not Null | Default | Primary Key")
for column in columns:
    print(f"{column[0]} | {column[1]} | {column[2]} | {column[3]} | {column[4]} | {column[5]}")

conn.close()