
import argparse
import sys

import cv2
import numpy as np
import random

EMOTIONS = ["Angry", "Disgust", "Fear", "Happy", "Sad", "Surprise", "Neutral"]


def parse_args():
    parser = argparse.ArgumentParser(description="Ultra Simple Emotion Recognition Demo")
    parser.add_argument("--source", default="0",
                        help="Video source: 0 for webcam (default) or path to video file")
    parser.add_argument("--scale", type=float, default=1.3,
                        help="Scale factor for face detection")
    parser.add_argument("--min-neighbors", type=int, default=5,
                        help="minNeighbors for face detection")
    return parser.parse_args()


def to_source(value):
    if value.isdigit():
        return int(value)
    return value


def main():
    args = parse_args()

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    if face_cascade.empty():
        print("Erreur : impossible de charger le cascade classifier Haar.")
        print("Vérifiez l'installation d'opencv et la présence du fichier:",
              cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
        sys.exit(1)

    source = to_source(args.source)
    cap = cv2.VideoCapture(source)

    if not cap.isOpened():
        print(f"Erreur : impossible d'ouvrir la source vidéo '{args.source}'.")
        sys.exit(1)

    print("appuyez sur q pour quitter")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Fin du flux vidéo ou impossible de lire la frame.")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(gray, args.scale, args.min_neighbors)

        for (x, y, w, h) in faces:
            emotion = random.choice(EMOTIONS)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
            cv2.putText(frame, emotion, (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.9, (0, 255, 0), 2)

        cv2.imshow("Emotion Recognition Demo", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

