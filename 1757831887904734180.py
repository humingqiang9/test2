from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid
import json

app = FastAPI()

# Model for our POST request data
class PostData(BaseModel):
    name: str
    message: str
    priority: int = 1

# Simple in-memory storage (in a real app, you'd use a database)
saved_posts = []

@app.post("/submit-post/")
async def submit_post(post_data: PostData):
    """Accepts a POST request with name, message, and priority"""
    # Add a unique ID to the post
    post_entry = {
        "id": str(uuid.uuid4()),
        "name": post_data.name,
        "message": post_data.message,
        "priority": post_data.priority
    }
    
    # Save to our in-memory storage
    saved_posts.append(post_entry)
    
    return {
        "status": "success",
        "message": "Post saved successfully",
        "data": post_entry
    }

@app.get("/posts/")
async def get_posts():
    """Returns all saved posts"""
    return {"posts": saved_posts}

@app.get("/")
async def root():
    return {"message": "FastAPI POST endpoint is running!"}