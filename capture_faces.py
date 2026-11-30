import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        print("Camera not working")
        break

    cv2.imshow("Press S to Save | Q to Quit", frame)

    key = cv2.waitKey(1)

    # Press S to save a photo
    if key == ord('s'):
        cv2.imwrite("student_photo.jpg", frame)
        print("Photo saved!")

    # Press Q to close
    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()