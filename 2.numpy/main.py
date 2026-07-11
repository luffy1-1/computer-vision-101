import cv2
from pathlib import Path

script_dir = Path(__file__).parent
image_path = script_dir.parent / 'cat.jpeg'

image = cv2.imread(image_path)

image = image + 80
print(image.shape)
cv2.imshow('Cat', image)
cv2.waitKey(0)
cv2.destroyAllWindows()