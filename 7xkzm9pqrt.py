import cv2
import numpy as np
import random
import string

# Create a blank image (black) with dimensions 500x500 and 3 color channels (BGR)
image = np.zeros((500, 500, 3), dtype=np.uint8)

# Draw a colored rectangle on the image for visualization
# Blue rectangle
cv2.rectangle(image, (50, 50), (200, 200), (255, 0, 0), -1)

# Green rectangle
cv2.rectangle(image, (300, 50), (450, 200), (0, 255, 0), -1)

# Red rectangle
cv2.rectangle(image, (175, 250), (325, 400), (0, 0, 255), -1)

# Generate a random filename with 10 characters
random_filename = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10)) + '.png'

# Save the image
cv2.imwrite(random_filename, image)
print(f"Image saved as {random_filename}")