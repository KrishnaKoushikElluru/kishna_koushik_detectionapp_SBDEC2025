import cv2
import os

cap = cv2.VideoCapture(0)

#create output folder
os.makedirs("frames",exist_ok=True)
frame_count = 0

while True:
    ret,frame = cap.read()
    if not ret:
        break

    #show stream
    cv2.imshow("Camera Stream",frame)

    #save frame
    filename = f"frames/frame_{frame_count:06d}.jpg"
    cv2.imwrite(filename,frame)
    frame_count += 1

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()