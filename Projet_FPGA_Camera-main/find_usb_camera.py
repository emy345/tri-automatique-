import cv2
import threading
import time

def test_camera(index, results):
    """Test camera with timeout"""
    try:
        cap = cv2.VideoCapture(index)
        cap.set(cv2.CAP_PROP_OPEN_TIMEOUT_MSEC, 500)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret and frame is not None:
                h, w = frame.shape[:2]
                results[index] = f"✓ Index {index}: {w}x{h}"
            cap.release()
    except:
        pass

print("Scanning cameras (1-10)...")
results = {}
threads = []

for i in range(1, 11):
    t = threading.Thread(target=test_camera, args=(i, results))
    t.daemon = True
    threads.append(t)
    t.start()

for t in threads:
    t.join(timeout=2)

for i in range(1, 11):
    if i in results:
        print(results[i])

if results:
    print("\nFound cameras. Try one with: python camera_test.py (edit camera_test.py to change index)")
else:
    print("No USB cameras found at indexes 1-10. Index 0 (built-in) is current.")
