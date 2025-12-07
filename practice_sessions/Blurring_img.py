import cv2

img = cv2.imread(r"1.png")

if img is None:
    print("Error: Could not read image.")
    exit()

# Apply Gaussian Blur (15x15 kernel) mostly prefer odd number 
#as kernel size. More the size of kernel more stronger blur
#less the no of size less stronger the kernel

blur = cv2.GaussianBlur(img,(15,15),0)

#show both
cv2.imshow("Original", img)
cv2.imshow("Blur", blur)

# Wait for a key press
cv2.waitKey(0)
cv2.destroyAllWindows()

cv2.imwrite("blur.png",blur)