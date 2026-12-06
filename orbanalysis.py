
import os
import cv2
from tts.announce import announcer
import numpy as np


def get_denomination(filename):
    name = os.path.splitext(filename)[0]
    value = name.split()[0]

    if value.isdigit():
        value = int(value)

        if value in [10, 20, 50, 100, 200, 500]:
            return value

    return None


def currency_detection():

    orb = cv2.ORB_create(
        nfeatures=3000,
        scaleFactor=1.2,
        nlevels=8
    )

    capt = cv2.VideoCapture(0)

    if not capt.isOpened():
        print("Camera could not be opened")
        announcer("Camera could not be opened")
        return

    print("Capturing image...")

    ret, frame = capt.read()

    capt.release()

    if not ret or frame is None:
        print("Unable to capture image")
        announcer("Unable to capture image")
        return

    print("preprocessing is done...")

    gray = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2GRAY
    )

    gray = cv2.resize(
        gray,
        (800, 600)
    )

    kp1, des1 = orb.detectAndCompute(
        gray,
        None
    )

    if des1 is None or len(des1) < 2:
        print("Not enough features detected")
        announcer("Unable to detect currency. Please try again")
        return

    path = "notes"

    if not os.path.exists(path):
        print("Notes directory not found")
        announcer("Currency database not found")
        return

    denomination_scores = {}

    print("accessing notes directory...")

    for f in sorted(os.listdir(path)):

        file_path = os.path.join(
            path,
            f
        )

        if not os.path.isfile(file_path):
            continue

        train_img = cv2.imread(
            file_path
        )

        if train_img is None:
            continue

        train_gray = cv2.cvtColor(
            train_img,
            cv2.COLOR_BGR2GRAY
        )

        train_gray = cv2.resize(
            train_gray,
            (800, 600)
        )

        kp2, des2 = orb.detectAndCompute(
            train_gray,
            None
        )

        if des2 is None or len(des2) < 2:
            continue

        bf = cv2.BFMatcher(
            cv2.NORM_HAMMING
        )

        try:
            matches = bf.knnMatch(
                des1,
                des2,
                k=2
            )
        except cv2.error:
            continue

        good = []

        for pair in matches:

            if len(pair) < 2:
                continue

            m, n = pair

            if m.distance < 0.75 * n.distance:
                good.append(m)

        count = len(good)

        denomination = get_denomination(
            f
        )

        if denomination is not None:

            if denomination not in denomination_scores:
                denomination_scores[denomination] = []

            denomination_scores[denomination].append(
                count
            )

        print(
            f"{f} matches: {count}"
        )

    if not denomination_scores:
        print("No currency images found")
        announcer("Unable to detect currency")
        return

    final_scores = {}

    for denomination, scores in denomination_scores.items():

        scores.sort(
            reverse=True
        )

        top_scores = scores[:3]

        if len(top_scores) == 1:

            score = top_scores[0]

        elif len(top_scores) == 2:

            score = (
                top_scores[0] * 0.7
                +
                top_scores[1] * 0.3
            )

        else:

            score = (
                top_scores[0] * 0.6
                +
                top_scores[1] * 0.25
                +
                top_scores[2] * 0.15
            )

        final_scores[denomination] = score

    sorted_scores = sorted(
        final_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    print()
    print("DENOMINATION SCORES")

    for denomination, score in sorted_scores:

        print(
            denomination,
            "=>",
            round(score, 2)
        )

    best_denomination = sorted_scores[0][0]
    best_score = sorted_scores[0][1]

    print()
    print(
        "BEST DENOMINATION:",
        best_denomination
    )

    print(
        "BEST SCORE:",
        round(best_score, 2)
    )

    if len(sorted_scores) > 1:

        second_score = sorted_scores[1][1]

        difference = (
            best_score
            -
            second_score
        )

        print(
            "SCORE DIFFERENCE:",
            round(difference, 2)
        )

        if difference < 3:

            print(
                "Detection is uncertain"
            )

            announcer(
                "Unable to clearly detect the currency. Please try again"
            )

            return

    if best_score < 8:

        print(
            "Confidence too low"
        )

        announcer(
            "Unable to detect currency. Please try again"
        )

        return

    print(
        "Detected note:",
        best_denomination
    )

    announcer(
        str(best_denomination)
        +
        " Rupees is detected"
    )

