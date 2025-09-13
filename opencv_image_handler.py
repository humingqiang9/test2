import cv2
import numpy as np
import uuid
import os
import sys

def create_sample_image():
    """Create a sample image with a colored pattern"""
    # Create a gradient background
    img = np.zeros((400, 400, 3), dtype=np.uint8)
    
    # Create a gradient effect
    for i in range(400):
        img[i, :, 0] = i // 2  # Blue channel gradient
        img[:, i, 1] = i // 3  # Green channel gradient
    
    # Draw a circle in the center
    cv2.circle(img, (200, 200), 100, (255, 255, 255), 2)
    
    # Add some text
    cv2.putText(img, 'OpenCV Demo', (100, 350), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
    
    return img

def load_or_create_image(image_path=None):
    """Load an image from path or create a new one if path is None or invalid"""
    if image_path and os.path.exists(image_path):
        img = cv2.imread(image_path)
        if img is not None:
            print(f"Loaded image from {image_path}")
            return img
        else:
            print(f"Failed to load image from {image_path}, creating a new one")
    
    print("Creating a new sample image")
    return create_sample_image()

def save_image_with_random_name(image):
    """Save the image with a random filename"""
    # Generate a random filename
    random_filename = f"opencv_image_{uuid.uuid4().hex}.jpg"
    
    # Save the image
    success = cv2.imwrite(random_filename, image)
    
    if success:
        print(f"Image saved successfully as {random_filename}")
        return random_filename
    else:
        print("Error saving the image")
        return None

def main():
    # Check if an image path was provided as command line argument
    image_path = sys.argv[1] if len(sys.argv) > 1 else None
    
    # Load existing image or create a new one
    image = load_or_create_image(image_path)
    
    # Save with random name
    saved_filename = save_image_with_random_name(image)
    
    if saved_filename:
        print(f"Process completed. Image saved as {saved_filename}")
    else:
        print("Process failed.")

if __name__ == "__main__":
    main()