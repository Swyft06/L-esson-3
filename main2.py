import cv2
image = cv2.imread("pikachu.png")
cv2.imshow("Original",image)
image2 = cv2.cvtColor(image,cv2.COLOR_BGR2HSV)
cv2.imshow("New img",image2)
cv2.waitKey(0)
cv2.destroyAllWindows()