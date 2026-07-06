import cv2

image = cv2.imread('cat.jpeg')

# cv2.imshow("My image", image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

print(image.shape) #print (height, width, color channels) = (678, 452, 3)

pixel = image[100,200] 

print(pixel) #[blue green red] in openCV

# for i in range(0,100):
#     pixel = image[i, 200] 
#     image[i,200] = [0,0,pixel[2]]

#crop an image 
cropped = image[100:300, 200:400]
#resize
resized = cv2.resize(image, (300,300))
#rotate an image
rotated = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
#flip an image
flipped = cv2.flip(image, -1) # 0 -> vertical flip, 1 -> horizontal flip, -1 -> both flip

#converting to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

#saving an image
cv2.imwrite("output.jpg", gray)
# cv2.imshow("My image", gray)
# cv2.waitKey(0)
# cv2.destroyAllWindows()