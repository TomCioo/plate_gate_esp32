
import argparse
import csv
import os

import cv2 as cv
from fast_plate_ocr import LicensePlateRecognizer

import config
from detector.plate_detector import PlateDetector
from ocr.plate_reader import PlateOCR
from frame_utils import crop_plate


def load_ground_truth(path):
    if path is None:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        path = os.path.join(base_dir, "data", "images_ground_truth.csv")

    result = []

    with open(path, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.reader(file,delimiter=";")

        for row in reader:
            if not row or len(row) < 2:
                continue

            filename = row[0].strip()
            plate = row[1].replace(" ", "").upper()

            if not filename or not plate:
                continue

            result.append((filename, plate))

    return result


def classify(expected_plate, recognized_plate):
    if recognized_plate is None:
        return "none"

    if expected_plate == recognized_plate:
        return "correct"

    return "wrong"


def summarize(results):
    if not results:
        return {
            "correct": 0,
            "wrong": 0,
            "none": 0,
            "correct_percentage": 0
        }

    correct = results.count("correct")
    wrong = results.count("wrong")
    none = results.count("none")

    correct_percentage = correct / len(results) * 100

    return {
        "correct": correct,
        "wrong": wrong,
        "none": none,
        "correct_percentage": correct_percentage
    }


def parse_args():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, "data")

    parser = argparse.ArgumentParser(description="Evaluate license plate OCR")

    parser.add_argument(
        "--csv",
        default=os.path.join(data_dir, "images_ground_truth.csv"),
        help="Path to ground truth CSV file"
    )

    parser.add_argument(
        "--images",
        default=os.path.join(data_dir, "test_images"),
        help="Path to images directory"
    )

    return parser.parse_args()


def main():
    args = parse_args()

    ground_truth = dict(load_ground_truth(args.csv))

    recognizer = LicensePlateRecognizer(
        config.OCR_MODEL,
        device="cpu"
    )

    detector = PlateDetector(
        model_path=config.MODEL_PATH,
        detection_confidence=config.DETECTION_CONFIDENCE
    )

    ocr = PlateOCR(
        ocr_confidence=config.OCR_CONFIDENCE,
        recognizer=recognizer
    )

    results = []
    detection_missing = 0

    for image_name in sorted(os.listdir(args.images)):
        path = os.path.join(args.images, image_name)

        if not os.path.isfile(path):
            continue

        if image_name not in ground_truth:
            print(f"Brak ground truth dla pliku: {image_name}")
            continue

        image = cv.imread(path)

        if image is None:
            print(f"Nie można wczytać obrazu: {image_name}")
            continue

        expected_plate = ground_truth[image_name]

        plates = detector.detect(image)

        if not plates:
            detection_missing += 1
            results.append("none")
            print(
                f"[BRAK DETEKCJI] Plik: {image_name} | "
                f"Prawda: {expected_plate} | Odczyt: None"
            )
            continue

        plate = max(plates, key=lambda element: element[4])

        bbox = (plate[0], plate[1], plate[2], plate[3])

        plate_crop = crop_plate(
            bbox,
            config.PLATE_CROP_PADDING,
            image
        )

        recognized_plate = None

        if plate_crop is not None:
            recognized_plate = ocr.read(plate_crop)

        classification = classify(expected_plate, recognized_plate)
        results.append(classification)

        if classification != "correct":
            print(
                f"[{classification.upper()}] Plik: {image_name} | "
                f"Prawda: {expected_plate} | "
                f"Odczyt: {recognized_plate}"
            )

    summary = summarize(results)

    print("\n========== EVALUATION SUMMARY ==========")
    print(f"Poprawne odczyty: {summary['correct']}")
    print(f"Błędne odczyty: {summary['wrong']}")
    print(f"Brak odczytu: {summary['none']}")
    print(f"Brak detekcji: {detection_missing}")
    print(f"Poprawność: {summary['correct_percentage']:.2f}%")
    print(f"Liczba ocenionych zdjęć: {len(results)}")
    print("========================================")


if __name__ == "__main__":
    main()
