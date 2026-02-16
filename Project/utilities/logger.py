import logging
import os
import datetime

def configure_logger():
    logger = logging.getLogger("selenium_tests")

    if not logger.handlers:
        logger.setLevel(logging.DEBUG)

        log_dir = "/home/coder/project/workspace/Project/logs"
        os.makedirs(log_dir, exist_ok=True)

        timestamp = datetime.datetime.now().strftime("%Y-%m-%d")
        log_file_path = os.path.join(log_dir, f"log_{timestamp}.log")

        file_handler = logging.FileHandler(log_file_path, mode='a', encoding='utf-8', delay=False)
        file_handler.setLevel(logging.DEBUG)

        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)

        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger
