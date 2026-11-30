from deepface import DeepFace
import cv2
import csv
import os
from datetime import datetime

# ---------------- STUDENT DETAILS ----------------

name = "Harshitha"
roll_no = "25SP01060"


# ---------------- ATTENDANCE FUNCTION ----------------

def mark_attendance():

    file_name = "attendance.csv"

    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    # Check if attendance file already exists
    if os.path.isfile(file_name):

        with open(file_name, mode="r") as file:

            reader = csv.reader(file)

            for row in reader:

                # Check if this roll number is already
                # marked present today
                if len(row) >= 3:
                    if row[1] == roll_no and row[2] == date:

                        print("Attendance already marked today!")
                        return

    # Save new attendance
    file_exists = os.path.isfile(file_name)

    with open(file_name, mode="a", newline="") as file:

        writer = csv.writer(file)

        # Add headings if file is new
        if not file_exists:
            writer.writerow(
                ["Name", "Roll Number", "Date", "Time", "Status"]
            )

        writer.writerow(
            [name, roll_no, date, time, "Present"]
        )

    print("Attendance marked successfully!")


# ---------------- CAMERA ----------------

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        print("Camera not working")
        break

    cv2.imshow(
        "Face Attendance - Press S to Scan | Q to Quit",
        frame
    )

    key = cv2.waitKey(1) & 0xFF

    # Press S to scan
    if key == ord("s"):

        print("Scanning face...")

        cv2.imwrite("current_face.jpg", frame)

        try:

            result = DeepFace.verify(
                img1_path="dataset/student1/student_photo.jpg",
                img2_path="current_face.jpg",
                model_name="Facenet512",
                detector_backend="skip",
                enforce_detection=False
            )

            if result["verified"]:

                print("Face Recognized!")
                print("Confidence:", result["confidence"])

                mark_attendance()

            else:
                print("Face Not Recognized")

        except Exception as e:
            print("Error:", e)

    # Press Q to close
    if key == ord("q"):
        break


cap.release()
cv2.destroyAllWindows()