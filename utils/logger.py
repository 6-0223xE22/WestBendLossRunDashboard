import os
import logging

def setup_logger(name: str, log_file: str, level=logging.INFO):
    # Ensure 'logs/' directory exists
    os.makedirs('logs', exist_ok=True)

    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Avoid duplicate handlers if logger is reused
    if not logger.handlers:
        file_handler = logging.FileHandler(f'logs/{log_file}', encoding='utf-8')
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger
