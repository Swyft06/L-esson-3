import cv2
image = cv2.imread("pikachu.png")
cv2.imshow("Original Image",image)
grayimage = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
cv2.imshow("Gray img",grayimage)
cv2.waitKey(0)
cv2.destroyAllWindows()