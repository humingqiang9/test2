from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
import json
import random
import string
import os

app = FastAPI()

class PostData(BaseModel):
    name: str
    message: str
    timestamp: str = None

def generate_random_filename():
    """Generate a random filename with .py extension"""
    random_name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"{random_name}.py"

@app.post("/save_post/")
async def save_post_data(data: PostData):
    """Endpoint to save POST data to a randomly named .py file"""
    try:
        # Generate a random filename
        filename = generate_random_filename()
        
        # Create the content for the file
        file_content = f"""# Saved POST data
post_data = {json.dumps(data.dict(), indent=2)}
"""
        
        # Write the content to the file
        with open(filename, "w") as file:
            file.write(file_content)
        
        return {
            "message": "Data saved successfully",
            "filename": filename,
            "data": data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error saving data: {str(e)}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)