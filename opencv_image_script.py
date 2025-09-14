import cv2
import numpy as np
import uuid
import os

# Create a simple image (black background with a colored rectangle)
image = np.zeros((400, 400, 3), dtype=np.uint8)
# Add a blue rectangle
image[100:300, 100:300] = [255, 0, 0]  # BGR format (Blue)

# Add some additional shapes to make it more interesting
# Add a green circle
cv2.circle(image, (200, 200), 50, (0, 255, 0), -1)  # Green circle
# Add a red line
cv2.line(image, (0, 0), (400, 400), (0, 0, 255), 5)  # Red line

print("Image created successfully!")

# Generate a random filename
random_filename = str(uuid.uuid4())[:8] + ".jpg"

# Save the image
cv2.imwrite(random_filename, image)
print(f"Image saved as {random_filename}")

# Verify the file was saved
if os.path.exists(random_filename):
    print(f"File {random_filename} successfully saved!")
    # Get image dimensions
    height, width, channels = image.shape
    print(f"Image dimensions: {width}x{height} with {channels} channels")
else:
    print("Error saving the file.")