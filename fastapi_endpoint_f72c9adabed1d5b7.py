from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the FastAPI app instance
app = FastAPI(title="Sample POST API", description="An API with a POST endpoint")

# Define a model for our POST request data
class PostData(BaseModel):
    name: str
    age: int
    email: str
    message: str = None

# Define a POST endpoint
@app.post("/submit-data/", status_code=201)
async def submit_data(data: PostData):
    """
    Accepts a POST request with JSON data and logs it.
    Returns a success message with the received data.
    """
    try:
        # Log the received data
        logger.info(f"Received data: {data}")
        
        # In a real application, you might save this to a database
        # For now, we'll just return a success response
        return {
            "message": "Data received successfully",
            "received_data": data.dict(),
            "status": "success"
        }
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

# Health check endpoint
@app.get("/health/")
async def health_check():
    """
    Simple health check endpoint.
    """
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)