from pathlib import Path
import os

# LOGI
BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "logs" / "system.log"
LOG_LEVEL = "DEBUG"
CONSOLE_LOG_LEVEL = "INFO"

# ŹRÓDŁO WIDEO
VIDEO_SOURCE =  BASE_DIR / "data" / "test_videos" / "test3.mp4"  # później RTSP

# MODEL
MODEL_PATH = BASE_DIR / "models" / "license_plate_detector.pt"

# ESP
ESP_IP = "192.168.1.34"
USE_FAKE_GATE = True
FAKE_GATE_SUCCESS = True

# ROI (x1, y1, x2, y2) – na razie cały obraz
ROI = None

# PLATE DETECTOR
DETECTION_CONFIDENCE = 0.5

# OCR PLATE READER
OCR_MODEL = "cct-xs-v2-global-model"
OCR_CONFIDENCE = 0.5
OCR_HISTORY_SIZE = 20
OCR_VOTING_MIN_READS = 6 # dac 6

#VOTING OCR
OCR_VOTING_MIN_RATIO = 0.6

# DECISION MANAGER
OPEN_COOLDOWN = 15 # gdyz brama otwiera sie dlugo
RETRY_COOLDOWN = 1.0
PLATE_COOLDOWN = 50.0 #chroni przed nowym albo odrodzonym ID w ciągu 50 s,

# PLATE TRACKER
TRACKER_MAX_AGE = 10
TRACKER_MIN_HITS = 3
TRACKER_IOU_THRESHOLD = 0.3

#MAIN
MIN_PLATE_WIDTH = 120
MIN_PLATE_HEIGHT = 35
PLATE_CROP_PADDING = 10
OCR_INTERVAL_FRAMES = 5
DISPLAY_WIDTH = 1280
DISPLAY_HEIGHT = 720
MAX_MISSING_FRAMES = 13 #13 chroni przed zwykłą przerwą w detekcjach, ale nie przed migotaniem.
