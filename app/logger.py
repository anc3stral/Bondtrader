import logging
import os

import config


def setup_logger():

    os.makedirs(config.LOG_FOLDER, exist_ok=True)

    logger = logging.getLogger("BondTraderAI")

    logger.setLevel(logging.INFO)

    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler = logging.FileHandler(
        os.path.join(
            config.LOG_FOLDER,
            config.LOG_FILE
        ),
        encoding="utf-8"
    )

    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()

    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    logger.addHandler(console_handler)

    return logger