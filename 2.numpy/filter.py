import numpy as np

image = np.array([
    [10, 20, 30, 40, 50],
    [20, 30, 40, 50, 60],
    [30, 40, 50, 60, 70],
    [40, 50, 60, 70, 80],
    [50, 60, 70, 80, 90]
], dtype=np.uint8)

#a simple averaging kernel
kernel = np.ones((3,3)) / 9
output = np.zeros((3,3))

for i in range(3):
    for j in range(3):

        region = image[i:i+3, j:j+3]
        output[i,j] = np.sum(region * kernel)
print(output)