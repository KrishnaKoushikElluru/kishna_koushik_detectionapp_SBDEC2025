import cv2

img = cv2.imread(r"1.png")
if img is None:
    print("Error: Could not read image.")
    exit()
_,thresh = cv2.threshold(img,127,255,cv2.THRESH_BINARY)
cv2.imshow("Original", img)
cv2.imshow("Thresh", thresh)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("thresh1.png",thresh)