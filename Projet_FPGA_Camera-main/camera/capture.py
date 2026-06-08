import cv2
import sys
from utils.config import USB_CAMERA_INDEX, CAMERA_SCAN_MAX


def open_camera(index, backend=cv2.CAP_DSHOW):
    """Ouvre la caméra avec un backend Windows plus stable."""
    try:
        cap = cv2.VideoCapture(index, backend)
        if cap.isOpened():
            return cap
    except Exception:
        pass
    return cv2.VideoCapture(index)


def list_available_cameras(max_index=CAMERA_SCAN_MAX):
    """Scanne et retourne les indices des caméras détectées."""
    found = []
    for i in range(max_index):
        cap = open_camera(i)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret and frame is not None:
                found.append(i)
            cap.release()
    return found


def choose_camera_index(candidates, default=None):
    """Choisit l'index de caméra à utiliser."""
    if not candidates:
        return None

    if default in candidates:
        print(f"Utilisation du port USB configuré: index={default}")
        return default

    print("Indices de caméras disponibles:", candidates)
    if sys.stdin is not None and sys.stdin.isatty():
        choice = input("Entrez l'index de la caméra USB à utiliser (laisser vide pour choisir le plus élevé) : ").strip()
        if choice.isdigit():
            return int(choice)

    chosen = max(candidates)
    print(f"Aucun index configuré valide, utilisation de l'index le plus élevé: {chosen}")
    return chosen


# تشغيل الكاميرا
def init_camera(index=None):

    if index is None:
        # Essayer d'abord l'index USB configuré
        cap = open_camera(USB_CAMERA_INDEX)
        if cap.isOpened():
            ret, test_frame = cap.read()
            if ret and test_frame is not None:
                print(f"Camera trouvée à l'index {USB_CAMERA_INDEX}")
                return cap
            cap.release()

        # Scanner les autres caméras
        candidates = list_available_cameras()
        if not candidates:
            raise Exception("Aucune caméra USB détectée")

        chosen = choose_camera_index(candidates, default=USB_CAMERA_INDEX)
        if chosen is None:
            raise Exception("Aucune caméra USB valide sélectionnée")

        cap = open_camera(chosen)
        if cap.isOpened():
            print(f"Camera sélectionnée à l'index {chosen}")
            return cap
        raise Exception(f"Camera à l'index {chosen} non détectée")
    else:
        cap = open_camera(index)
        if not cap.isOpened():
            raise Exception(f"Camera à l'index {index} non détectée")
        return cap


# أخذ صورة
def capture_frame(cap, target_width=960):

    ret, frame = cap.read()

    # إذا فشل
    if not ret:
        return None

    # resize
    h, w = frame.shape[:2]

    if w > target_width:

        scale = target_width / float(w)

        frame = cv2.resize(
            frame,
            (int(w * scale), int(h * scale))
        )

    return frame