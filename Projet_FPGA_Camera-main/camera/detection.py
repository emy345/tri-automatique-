import cv2
import numpy as np

from utils.config import MIN_AREA


def find_objects(mask):
    """Trouve le plus grand objet dans le masque"""
    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    valid = [c for c in contours if cv2.contourArea(c) > MIN_AREA]

    if not valid:
        return []

    biggest = max(valid, key=cv2.contourArea)
    return [biggest]


def detect_corners_sharp(contour):
    """Detecte les coins nets"""
    epsilon = 0.005 * cv2.arcLength(contour, True)
    approx = cv2.approxPolyDP(contour, epsilon, True)
    return len(approx)


def is_cylindrical(contour, circularity):
    """Verifie si cylindrique"""
    if circularity >= 0.75:
        return True
    x, y, w, h = cv2.boundingRect(contour)
    aspect_ratio = w / float(h) if h > 0 else 0
    if 0.7 <= aspect_ratio <= 1.3 and circularity >= 0.65:
        return True
    return False


def is_cube(contour, corners, ratio):
    """Verifie si cube"""
    if corners != 4:
        return False
    if 0.75 <= ratio <= 1.25:
        return True
    return False


def extract_features(contour):
    """Extrait toutes les caracteristiques du contour"""
    area      = cv2.contourArea(contour)
    perimeter = cv2.arcLength(contour, True)

    # Coins stricts
    epsilon_sharp = 0.003 * perimeter
    approx_sharp  = cv2.approxPolyDP(contour, epsilon_sharp, True)
    sharp_corners = len(approx_sharp)

    # Coins larges (forme generale)
    epsilon = 0.04 * perimeter
    approx  = cv2.approxPolyDP(contour, epsilon, True)
    corners = len(approx)

    # Circularite
    circularity = 0
    if perimeter > 0:
        circularity = (4 * np.pi * area) / (perimeter * perimeter)

    # Bounding box
    x, y, w, h = cv2.boundingRect(contour)
    ratio_wh = w / float(h) if h > 0 else 1.0   # W/H
    ratio_hw = h / float(w) if w > 0 else 1.0   # H/W

    # Solidite
    hull      = cv2.convexHull(contour)
    hull_area = cv2.contourArea(hull)
    solidity  = area / hull_area if hull_area > 0 else 0.0

    cx = x + w // 2
    cy = y + h // 2

    return {
        "area":          area,
        "perimeter":     perimeter,
        "corners":       corners,
        "sharp_corners": sharp_corners,
        "circularity":   circularity,
        "bbox":          (x, y, w, h),
        "ratio":         ratio_wh,
        "ratio_hw":      ratio_hw,
        "solidity":      solidity,
        "center":        (cx, cy),
    }


def classify_shape(features):
    """
    Classification basee sur les vraies mesures de vos objets :

    CYLINDRE  : corners=4 | circ~0.47 | ratio_hw~1.51 | solidity~0.89
    CUBE      : corners=4 | circ~0.78 | ratio_wh~1.00 | solidity~0.97
    TRIANGLE  : corners=3 | circ~0.65 | ratio_wh~1.05 | solidity~0.97
    """

    corners  = features["corners"]
    circ     = features["circularity"]
    ratio_wh = features["ratio"]
    ratio_hw = features["ratio_hw"]
    solidity = features["solidity"]

    # DEBUG - decommenter pour voir les valeurs en direct
    # print(f"corners={corners} | circ={circ:.2f} | ratio_wh={ratio_wh:.2f} | ratio_hw={ratio_hw:.2f} | solidity={solidity:.2f}")

    # ── PRIORITE 1 : TRIANGLE ─────────────────────────────────────
    # corners=3, circ=0.65, ratio_wh=1.05, solidity=0.97
    # Seule forme avec 3 coins → tres fiable
    if corners == 3:
        return "TRIANGLE"

    # ── PRIORITE 2 : CYLINDRE ─────────────────────────────────────
    # corners=4, circ=0.47, ratio_hw=1.51, solidity=0.89
    # Cle : ratio_hw > 1.3 (haut et etroit) ET circ < 0.60
    if ratio_hw >= 1.3 and circ < 0.60:
        return "CYLINDRE"

    # Cylindre un peu penche
    if ratio_hw >= 1.2 and circ < 0.55:
        return "CYLINDRE"

    # ── PRIORITE 3 : CUBE ─────────────────────────────────────────
    # corners=4, circ=0.78, ratio_wh=1.00, solidity=0.97
    # Cle : ratio_wh proche de 1 ET circ > 0.65 ET solidity > 0.93
    if corners == 4 and 0.75 <= ratio_wh <= 1.30 and circ >= 0.65 and solidity >= 0.93:
        return "CUBE"

    # Cube legerement de travers
    if corners == 4 and 0.60 <= ratio_wh <= 1.50 and circ >= 0.60 and solidity >= 0.90:
        return "CUBE"

    # ── UNKNOWN ───────────────────────────────────────────────────
    return "UNKNOWN"
