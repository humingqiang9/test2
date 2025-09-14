import sqlite3
import random
import string

def create_random_table():
    # Generate a random database name
    db_name = ''.join(random.choices(string.ascii_lowercase, k=8)) + '.db'
    
    # Connect to SQLite database (or create it if it doesn't exist)
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    # Create a sample table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        age INTEGER,
        department TEXT,
        salary REAL
    )
    ''')
    
    # Insert sample data
    sample_data = [
        ('John Doe', 30, 'Engineering', 75000.0),
        ('Jane Smith', 25, 'Marketing', 65000.0),
        ('Mike Johnson', 35, 'Sales', 70000.0),
        ('Emily Brown', 28, 'HR', 60000.0),
        ('David Wilson', 32, 'Engineering', 80000.0)
    ]
    
    cursor.executemany('''
    INSERT OR IGNORE INTO employees (id, name, age, department, salary)
    VALUES (?, ?, ?, ?, ?)
    ''', [(i+1, *data) for i, data in enumerate(sample_data)])
    
    # Commit changes and close connection
    conn.commit()
    conn.close()
    
    print(f"Database '{db_name}' created with table 'employees' and sample data.")

if __name__ == "__main__":
    create_random_table()