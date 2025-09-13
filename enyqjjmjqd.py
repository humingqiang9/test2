import requests
import json

def call_rest_api(url, method='GET', headers=None, data=None):
    """
    Function to call a REST API using the Requests library
    
    Parameters:
    url (str): The API endpoint URL
    method (str): HTTP method (GET, POST, PUT, DELETE)
    headers (dict): Optional headers to send with the request
    data (dict): Optional data to send with the request
    
    Returns:
    dict: JSON response from the API
    """
    
    # Set default headers if none provided
    if headers is None:
        headers = {'Content-Type': 'application/json'}
    
    try:
        # Make the appropriate request based on the method
        if method.upper() == 'GET':
            response = requests.get(url, headers=headers)
        elif method.upper() == 'POST':
            response = requests.post(url, headers=headers, data=json.dumps(data))
        elif method.upper() == 'PUT':
            response = requests.put(url, headers=headers, data=json.dumps(data))
        elif method.upper() == 'DELETE':
            response = requests.delete(url, headers=headers)
        else:
            raise ValueError(f"Unsupported HTTP method: {method}")
        
        # Raise an exception for bad status codes
        response.raise_for_status()
        
        # Return JSON response if available, otherwise return text
        try:
            return response.json()
        except json.JSONDecodeError:
            return {"text": response.text}
            
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None

def main():
    # Example 1: Simple GET request to a public API
    print("Example 1: GET request to JSONPlaceholder API")
    url = "https://jsonplaceholder.typicode.com/posts/1"
    result = call_rest_api(url, method='GET')
    
    if result:
        print(f"Response: {json.dumps(result, indent=2)}")
    
    print("\n" + "="*50 + "\n")
    
    # Example 2: POST request to create a new resource
    print("Example 2: POST request to JSONPlaceholder API")
    url = "https://jsonplaceholder.typicode.com/posts"
    new_post = {
        "title": "My New Post",
        "body": "This is the content of my new post.",
        "userId": 1
    }
    
    result = call_rest_api(url, method='POST', data=new_post)
    
    if result:
        print(f"Created post: {json.dumps(result, indent=2)}")

if __name__ == "__main__":
    main()