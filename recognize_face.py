from deepface import DeepFace
import cv2
import traceback

# Open laptop camera
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        print("Camera not working")
        break

    cv2.imshow(
        "Face Recognition - Press S | Q to Quit",
        frame
    )

    key = cv2.waitKey(1) & 0xFF

    if key == ord("s"):

        # Save current camera image
        cv2.imwrite("current_face.jpg", frame)

        print("Comparing faces... Please wait")

        try:
            result = DeepFace.verify(
                img1_path="dataset/student1/student_photo.jpg",
                img2_path="current_face.jpg",
                model_name="Facenet512",
                detector_backend="skip",
                enforce_detection=False
            )

            print("Result:", result)

            if result["verified"]:
                print("Face Recognized: Student 1")
            else:
                print("Face Not Recognized")

        except Exception as e:
            print("FULL ERROR:")
            print(str(e))
            traceback.print_exc()

    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()