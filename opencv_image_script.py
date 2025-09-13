import cv2
import numpy as np
import uuid
import os

# Create a simple image (black background with a white circle)
def create_sample_image():
    # Create a black image
    img = np.zeros((400, 400, 3), dtype=np.uint8)
    
    # Draw a white circle in the center
    cv2.circle(img, (200, 200), 100, (255, 255, 255), -1)
    
    return img

# Main execution
if __name__ == "__main__":
    # Create a sample image
    image = create_sample_image()
    
    # Generate a random filename
    random_filename = f"image_{uuid.uuid4().hex}.jpg"
    
    # Save the image
    success = cv2.imwrite(random_filename, image)
    
    if success:
        print(f"Image saved successfully as {random_filename}")
    else:
        print("Error saving the image")
        
    # Also save with a fixed name for verification
    cv2.imwrite("sample_image.jpg", image)
    print("Image also saved as sample_image.jpg for verification")