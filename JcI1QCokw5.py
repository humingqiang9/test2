#!/usr/bin/env python3
"""
A simple Python script to connect to Redis and set a key-value pair.
"""

import redis
import sys

def connect_to_redis(host='localhost', port=6379, db=0):
    """Create a connection to Redis."""
    try:
        r = redis.Redis(host=host, port=port, db=db, decode_responses=True)
        # Test the connection
        r.ping()
        print(f"Successfully connected to Redis at {host}:{port}")
        return r
    except redis.ConnectionError:
        print(f"Error: Could not connect to Redis at {host}:{port}")
        sys.exit(1)

def set_key_value(redis_conn, key, value):
    """Set a key-value pair in Redis."""
    try:
        redis_conn.set(key, value)
        print(f"Successfully set key '{key}' to value '{value}'")
    except Exception as e:
        print(f"Error setting key-value pair: {e}")

def main():
    # Connect to Redis
    r = connect_to_redis()
    
    # Set a sample key-value pair
    sample_key = "sample_key"
    sample_value = "sample_value"
    set_key_value(r, sample_key, sample_value)
    
    # Verify by getting the value back
    retrieved_value = r.get(sample_key)
    print(f"Retrieved value for '{sample_key}': {retrieved_value}")

if __name__ == "__main__":
    main()