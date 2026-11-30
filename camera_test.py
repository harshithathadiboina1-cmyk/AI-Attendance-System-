import cv2

# Open the laptop webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        print("Cannot access camera")
        break

    # Show camera window
    cv2.imshow("Camera Test", frame)

    # Press Q to close the camera
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the camera
cap.release()
cv2.destroyAllWindows()