#!/usr/bin/env python3
"""
A Python script using Requests to call a REST API
"""

import requests
import json


def call_rest_api(url):
    """
    Makes a GET request to the specified REST API endpoint
    
    Args:
        url (str): The URL of the REST API endpoint
    
    Returns:
        dict: The JSON response from the API or None if an error occurred
    """
    try:
        # Make a GET request to the API
        response = requests.get(url)
        
        # Raise an exception for bad status codes
        response.raise_for_status()
        
        # Parse and return JSON response
        return response.json()
        
    except requests.exceptions.RequestException as e:
        print(f"An error occurred while calling the API: {e}")
        return None
    except json.JSONDecodeError as e:
        print(f"Failed to decode JSON response: {e}")
        return None


def main():
    # Example API endpoint (JSONPlaceholder is a free testing API)
    api_url = "https://jsonplaceholder.typicode.com/posts/1"
    
    print(f"Calling REST API: {api_url}")
    
    # Call the REST API
    data = call_rest_api(api_url)
    
    if data:
        print("API Response:")
        print(json.dumps(data, indent=2))
    else:
        print("Failed to retrieve data from the API")


if __name__ == "__main__":
    main()