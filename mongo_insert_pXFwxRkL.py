#!/usr/bin/env python3
"""
PyMongo script to insert a document into a MongoDB collection
"""
import random
import string
from pymongo import MongoClient

def generate_random_string(length=10):
    """Generate a random string of fixed length"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def insert_document():
    """Insert a document into MongoDB"""
    # Connect to MongoDB (assuming it's running locally on default port)
    client = MongoClient('mongodb://localhost:27017/')
    
    # Access database and collection (they will be created if they don't exist)
    db = client['test_database']
    collection = db['test_collection']
    
    # Create a sample document
    document = {
        "name": "Jane Smith",
        "email": "jane.smith@example.com",
        "age": 25,
        "timestamp": random.randint(1000000, 9999999),
        "tags": ["python", "mongodb", "pymongo"]
    }
    
    # Insert the document
    result = collection.insert_one(document)
    
    print(f"Inserted document with ID: {result.inserted_id}")
    print(f"Document content: {document}")
    
    # Verify the insertion by finding the document
    found_document = collection.find_one({"_id": result.inserted_id})
    print(f"Retrieved document: {found_document}")
    
    # Close the connection
    client.close()

if __name__ == "__main__":
    insert_document()