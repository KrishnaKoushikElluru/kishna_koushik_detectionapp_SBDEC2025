import cv2

# Load an image
img = cv2.imread(r"1.png")   # Replace with your file path
# Check if image loaded correctly
if img is None:
    print("Error: Could not read image.")
    exit()
#convert to grey
gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

#shw both
cv2.imshow("Original", img)
cv2.imshow("Grey", gray)

# Wait for a key press
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite("gray.png",gray)