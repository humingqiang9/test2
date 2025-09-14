import cv2
import numpy as np
import os

# Create a simple test image (black image with a white rectangle)
image = np.zeros((400, 400, 3), dtype=np.uint8)
cv2.rectangle(image, (100, 100), (300, 300), (255, 255, 255), -1)

# Save the image
cv2.imwrite('test_image.jpg', image)
print("Test image created: test_image.jpg")

# Load the image
loaded_image = cv2.imread('test_image.jpg')

# Note: Skipping display functionality as it's not available in this environment

# Save a copy with a different name
cv2.imwrite('test_image_copy.jpg', loaded_image)
print("Image copy saved: test_image_copy.jpg")

# Verify files exist
if os.path.exists('test_image.jpg'):
    print("Original image exists")
    
if os.path.exists('test_image_copy.jpg'):
    print("Copy of image exists")