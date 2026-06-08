import cv2
import numpy as np

print("Scanning camera indexes...")
print("=" * 60)

for i in range(8):
    try:
        cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret and frame is not None:
                h, w = frame.shape[:2]
                print(f"\n✓ INDEX {i}: CAMERA FOUND")
                print(f"  Resolution: {w}x{h}")
                print(f"  Frame shape: {frame.shape}")
                
                # Try to detect if it's the built-in webcam or USB
                # USB cameras often have fixed focus, built-in has autofocus
                prop_focus = cap.get(cv2.CAP_PROP_FOCUS_MODE)
                print(f"  Focus mode: {prop_focus}")
                
                cv2.imshow(f"Camera Index {i}", frame)
                key = cv2.waitKey(2000)
                cv2.destroyAllWindows()
            cap.release()
        else:
            print(f"✗ INDEX {i}: Cannot open")
    except Exception as e:
        print(f"✗ INDEX {i}: Error - {e}")

print("\n" + "=" * 60)
print("\nUSE THE INDEX NUMBER FOR USB_CAMERA_INDEX IN utils/config.py")
print("Typically, USB cameras are higher index numbers (2, 3, etc.)")
