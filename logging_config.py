import logging

import config


def setup_logging():
    log_file = config.LOG_FILE
    log_level = config.LOG_LEVEL
    log_file.parent.mkdir(parents=True,exist_ok=True)

    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(lineno)d | %(message)s")

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setFormatter(formatter)

    logging.basicConfig(
        level=log_level,
        handlers=[console_handler, file_handler]
    )