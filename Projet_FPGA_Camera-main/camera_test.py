import cv2

cap = cv2.VideoCapture(0)
print("Using default backend")

while True:

    ret, frame = cap.read()

    if not ret:
        print("Camera error")
        break

    cv2.imshow("Camera Test", frame)

    # ESC pour quitter
    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()