import sqlite3
import random
import string

def generate_random_name(length=8):
    """Generate a random name for the database file"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))

def create_table():
    # Generate random database name
    db_name = generate_random_name() + ".db"
    print(f"Creating database: {db_name}")
    
    # Connect to SQLite database (or create it if it doesn't exist)
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    # Create a sample table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        age INTEGER
    )
    ''')
    
    # Commit changes and close connection
    conn.commit()
    conn.close()
    
    print(f"Table 'users' created successfully in {db_name}")

if __name__ == "__main__":
    create_table()