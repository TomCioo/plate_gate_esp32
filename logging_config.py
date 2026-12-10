import logging

import config


def setup_logging():
    log_file = config.LOG_FILE
    log_level = config.LOG_LEVEL
    console_log_level = config.CONSOLE_LOG_LEVEL

    log_file.parent.mkdir(parents=True,exist_ok=True)

    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(lineno)d | %(message)s")

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    console_handler.setLevel(console_log_level)

    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setFormatter(formatter)
    file_handler.setLevel(log_level)

    logging.basicConfig(
        level=log_level,
        handlers=[console_handler, file_handler]
    )

    logging.getLogger("urllib3").setLevel(logging.WARNING)
    logging.getLogger("easyocr").setLevel(logging.WARNING)
    logging.getLogger("ultralytics").setLevel(logging.WARNING)
