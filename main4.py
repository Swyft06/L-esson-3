import cv2
image = cv2.imread("pikachu.png")
cv2.imshow("Original",image)
t_lower = 500
t_upper = 1530
edge = cv2.Canny(image,t_lower,t_upper)
cv2.imshow("edge",edge)
cv2.waitKey(0)
cv2.destroyAllWindows()