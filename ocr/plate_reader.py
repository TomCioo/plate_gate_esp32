import re
import logging

import cv2 as cv


logger = logging.getLogger(__name__)


class PlateOCR:

    def __init__(self,recognizer,ocr_confidence):
        self.ocr_confidence = ocr_confidence
        self.recognizer = recognizer


    def plate_regex(self, text):

        pattern = r'^[A-Z]{2,3}[A-Z0-9]{4,5}$'

        return re.match(pattern,text) is not None


    def read(self, plate_img):

        if plate_img.size == 0:
            return None 

        plate_rgb = cv.cvtColor(plate_img, cv.COLOR_BGR2RGB)

        result = self.recognizer.run_one(plate_rgb,return_confidence=True)

        if result.plate == "":
            return None

        if not any(char.isdigit() for char in result.plate):
            logger.debug("Candidate rejected: %s | No digits", result.plate)
            return None

        confidence = min(result.char_probs[:len(result.plate)])

        if confidence < self.ocr_confidence:
            logger.debug("Candidate rejected: %s | Low confidence: %.4f | Required: %.4f", result.plate, confidence, self.ocr_confidence)
            return None

        if not self.plate_regex(result.plate):
            logger.debug("Candidate rejected: %s | Invalid format", result.plate)
            return None

        return result.plate


        