import requests
import json
import random

def fetch_user_data(user_id):
    """
    Fetch user data from JSONPlaceholder API
    """
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raises an HTTPError for bad responses
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None

def create_post(title, body, user_id):
    """
    Create a new post using the JSONPlaceholder API
    """
    url = "https://jsonplaceholder.typicode.com/posts"
    post_data = {
        "title": title,
        "body": body,
        "userId": user_id
    }
    
    try:
        response = requests.post(url, json=post_data)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error creating post: {e}")
        return None

def main():
    print("REST API Client Example with Requests")
    print("=" * 40)
    
    # Fetch user data
    user_id = random.randint(1, 10)
    print(f"Fetching data for user ID: {user_id}")
    
    user_data = fetch_user_data(user_id)
    if user_data:
        print(f"User Name: {user_data['name']}")
        print(f"Email: {user_data['email']}")
        print(f"Company: {user_data['company']['name']}")
        print()
    
    # Create a new post
    print("Creating a new post...")
    new_post = create_post(
        title="My New Post",
        body="This is the content of my new post.",
        user_id=user_id
    )
    
    if new_post:
        print("Post created successfully!")
        print(f"Post ID: {new_post['id']}")
        print(f"Title: {new_post['title']}")
        print(f"Body: {new_post['body']}")

if __name__ == "__main__":
    main()