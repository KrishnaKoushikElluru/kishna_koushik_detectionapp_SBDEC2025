import cv2
# Load an image
img = cv2.imread(r"1.png")  

edges = cv2.Canny(img,100,200)
cv2.imshow("Edges",edges)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("edges.png",edges)