import cv2
import numpy as np
from pathlib import Path

script_dir = Path(__file__).parent
image_path = script_dir.parent / 'cat.jpeg'

image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

#create a filter
kernel = np.ones((3,3), dtype=np.float32) / 9

#create an output image
output = np.zeros_like(image, dtype=np.float32)

#slide the kernel over the image
height, width = image.shape

for i in range(1, height - 1):
    for j in range(1, width - 1):

        region = image[i-1:i+2, j-1:j+2]
        output[i, j] = np.sum(region * kernel)

#convert back to uint8
output = np.clip(output, 0, 255).astype(np.uint8)

cv2.imshow('Cat', image)
cv2.imshow('Cat Filtered', output)
cv2.waitKey(0)
cv2.destroyAllWindows()