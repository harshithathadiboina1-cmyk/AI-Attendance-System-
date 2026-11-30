from deepface import DeepFace
import cv2
import csv
import os
from datetime import datetime
from students import students


# ---------------- ATTENDANCE ----------------

def mark_attendance(name, roll_no):

    file_name = "attendance.csv"

    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    if os.path.isfile(file_name):

        with open(file_name, "r", newline="") as file:

            reader = csv.reader(file)

            for row in reader:

                if len(row) >= 3:
                    if row[1] == roll_no and row[2] == date:

                        print(name, "is already marked present today!")
                        return

    file_exists = os.path.isfile(file_name)

    with open(file_name, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(
                ["Name", "Roll Number", "Date", "Time", "Status"]
            )

        writer.writerow(
            [name, roll_no, date, time, "Present"]
        )

    print("Attendance marked successfully for", name)


# ---------------- FACE RECOGNITION ----------------

def recognize_student(image_path):

    best_student = None
    best_distance = 999

    for student_id, details in students.items():

        student_image = f"dataset/{student_id}/student_photo.jpg"

        if not os.path.exists(student_image):
            print("Photo not found for:", details["name"])
            continue

        print("Checking:", details["name"])

        try:

            result = DeepFace.verify(
                img1_path=student_image,
                img2_path=image_path,
                model_name="Facenet512",
                detector_backend="skip",
                enforce_detection=False
            )

            distance = result["distance"]

            print("Distance:", distance)
            print("Verified:", result["verified"])

            # Keep the student with the closest face match
            if distance < best_distance:
                best_distance = distance
                best_student = details

        except Exception as e:
            print("Error:", e)

    # FaceNet512 normally uses a threshold around 0.30 here.
    if best_student is not None and best_distance < 0.30:

        print("Best match distance:", best_distance)

        return best_student

    return None


# ---------------- CAMERA ----------------

cap = cv2.VideoCapture(0)

while True:

    ret, frame = cap.read()

    if not ret:
        print("Camera not working")
        break

    cv2.imshow(
        "Multi Student Attendance - Press S to Scan | Q to Quit",
        frame
    )

    key = cv2.waitKey(1) & 0xFF

    if key == ord("s"):

        print("\nScanning student...")

        cv2.imwrite("current_face.jpg", frame)

        student = recognize_student("current_face.jpg")

        if student:

            print("\nFace Recognized!")
            print("Name:", student["name"])
            print("Roll Number:", student["roll_no"])

            mark_attendance(
                student["name"],
                student["roll_no"]
            )

        else:

            print("\nStudent not recognized!")

    if key == ord("q"):
        break


cap.release()
cv2.destroyAllWindows()