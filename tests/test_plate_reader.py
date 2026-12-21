from types import SimpleNamespace

import numpy as np

from ocr.plate_reader import PlateOCR


class FakeRecognizer:
    def __init__(self, result=None):
        self.result = result
        self.called = False

    def run_one(self, image, return_confidence=False):
        self.called = True
        self.image = image
        return self.result


    
def test_empty_image_returns_none():
    recognizer = FakeRecognizer()
    ocr = PlateOCR(recognizer, 0.5)

    result = ocr.read(np.array([]))

    assert result is None
    assert recognizer.called is False


def test_correct_plate_with_high_confidence():
    recognizer = FakeRecognizer(
        SimpleNamespace(
            plate="KRA12345",
            char_probs=[0.9, 0.95, 0.92, 0.91, 0.94, 0.93, 0.96, 0.98]
        )
    )
    ocr = PlateOCR(recognizer, 0.5)

    result = ocr.read(np.zeros((100, 200, 3), dtype=np.uint8))

    assert result == "KRA12345"


def test_one_character_with_low_confidence():
    recognizer = FakeRecognizer(
        SimpleNamespace(
            plate="KRA12345",
            char_probs=[0.9, 0.95, 0.92, 0.91, 0.94, 0.93, 0.96, 0.3]
        )
    )
    ocr = PlateOCR(recognizer, 0.5)

    result = ocr.read(np.zeros((100, 200, 3), dtype=np.uint8))

    assert result is None


def test_invalid_plate_format():
    recognizer = FakeRecognizer(
        SimpleNamespace(
            plate="K3DOAKD0K2",
            char_probs=[0.9] * 7
        )
    )
    ocr = PlateOCR(recognizer, 0.5)

    result = ocr.read(np.zeros((100, 200, 3), dtype=np.uint8))

    assert result is None


def test_low_confidence_after_plate_text_is_ignored():
    recognizer = FakeRecognizer(
        SimpleNamespace(
            plate="KRA12345",
            char_probs=[0.9, 0.95, 0.92, 0.91, 0.94, 0.93, 0.96, 0.98, 0.1]
        )
    )
    ocr = PlateOCR(recognizer, 0.5)

    result = ocr.read(np.zeros((100, 200, 3), dtype=np.uint8))

    assert result == "KRA12345"


def test_recognizer_receives_rgb_image():
    recognizer = FakeRecognizer(
        SimpleNamespace(
            plate="KRA12345",
            char_probs=[0.9] * 8
        )
    )
    ocr = PlateOCR(recognizer, 0.5)

    # BGR: niebieski kanał ma wartość 255.
    image = np.zeros((100, 200, 3), dtype=np.uint8)
    image[:, :, 0] = 255

    result = ocr.read(image)

    assert result == "KRA12345"

    # Po konwersji BGR -> RGB niebieski jest w kanale 2.
    assert recognizer.image[0, 0, 0] == 0
    assert recognizer.image[0, 0, 1] == 0
    assert recognizer.image[0, 0, 2] == 255
