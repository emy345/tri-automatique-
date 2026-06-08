import time
import cv2

from camera.capture import init_camera, capture_frame
from camera.preprocess import preprocess
from camera.detection import (
    find_objects,
    extract_features,
    classify_shape
)

from communication.serial_send import initialize_fpga_connection, send_to_fpga
from utils.config import SHAPE_COLORS, USB_CAMERA_INDEX


def main():

    print("Initialisation de la connexion FPGA...")
    fpga_connected = initialize_fpga_connection()

    cap = init_camera(index=USB_CAMERA_INDEX)
    prev_time = time.time()

    while True:

        frame = capture_frame(cap)

        if frame is None:
            print("Frame introuvable, réinitialisation de la caméra...")
            cap.release()
            cap = init_camera(index=USB_CAMERA_INDEX)
            continue

        gray, blurred, binary, eroded, cleaned = preprocess(frame)
        contours = find_objects(cleaned)
        display = frame.copy()

        for contour in contours:

            features = extract_features(contour)
            shape = classify_shape(features)
            color = SHAPE_COLORS.get(shape, (255, 255, 255))

            x, y, w, h = features["bbox"]
            cx, cy = features["center"]

            cv2.drawContours(display, [contour], -1, color, 2)
            cv2.rectangle(display, (x, y), (x+w, y+h), color, 2)
            cv2.circle(display, (cx, cy), 4, color, -1)
            cv2.putText(display, shape, (x, y-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

            send_to_fpga(shape)

        current_time = time.time()
        fps = 1.0 / max(current_time - prev_time, 1e-6)
        prev_time = current_time

        cv2.putText(display, f"FPS: {fps:.1f}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        cv2.imshow("FPGA CAMERA PROJECT", display)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()