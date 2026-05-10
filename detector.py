import cv2
import sqlite3
from datetime import datetime
import os
import time

# Automatically create screenshots folder if missing
os.makedirs("screenshots", exist_ok=True)

# Load face detection model
face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

# Open webcam
camera = cv2.VideoCapture(0)

# Connect SQLite database
connection = sqlite3.connect("database/exam.db")
cursor = connection.cursor()

# Warning cooldown settings
last_warning_time = 0
warning_cooldown = 5  # seconds

while True:

    # Read webcam frame
    success, frame = camera.read()

    # Convert image to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect faces
    faces = face_detector.detectMultiScale(
        gray,
        1.3,
        5
    )

    # Current time for cooldown logic
    current_time = time.time()

    # Multiple person detection
    if len(faces) > 1 and (current_time - last_warning_time) > warning_cooldown:

        print("WARNING: Multiple Persons Detected")

        # Current timestamp
        time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Save warning into database
        cursor.execute(
            "INSERT INTO warnings (warning_type, timestamp) VALUES (?, ?)",
            ("Multiple Persons", time_now)
        )

        # Screenshot filename
        file_name = os.path.join(
            "screenshots",
            f"warning_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        )

        # Save screenshot
        saved = cv2.imwrite(file_name, frame)

        if saved:
            print("Screenshot Saved Successfully")
        else:
            print("Screenshot Saving Failed")

        # Save database changes
        connection.commit()

        # Update warning timer
        last_warning_time = current_time

    # Draw rectangles around detected faces
    for (x, y, w, h) in faces:

        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

    # Show webcam window
    cv2.imshow("AI Exam Proctor System", frame)

    # Press ESC key to exit
    if cv2.waitKey(1) == 27:
        break

# Release resources
camera.release()
connection.close()
cv2.destroyAllWindows()