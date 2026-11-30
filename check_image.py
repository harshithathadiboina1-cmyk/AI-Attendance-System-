import cv2
import os

image_path = "dataset/student1/student_photo.jpg"

print("File exists:", os.path.exists(image_path))

img = cv2.imread(image_path)

if img is None:
    print("Image cannot be read")
else:
    print("Image loaded successfully")
    print("Image shape:", img.shape)