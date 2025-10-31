import cv2

# Open the default camera (0)
camera = cv2.VideoCapture(1)


if not camera.isOpened():
    print("Error: Camera not found or cannot be opened.")
    exit()

while True:
    ret, frame = camera.read()
    if not ret:
        print("Failed to grab frame.")
        break

    # Show the camera frame
    cv2.imshow("Camera", frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
