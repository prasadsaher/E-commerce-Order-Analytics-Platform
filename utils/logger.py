import logging
import os
from utils.config_reader import load_config

def setup_logger(logfile="logs/pipeline.log"):
    #create logs directory if missing 
    os.makedirs("logs",exist_ok=True)
    
    logger =logging.getLogger("data_pipeline")
    logger.setLevel(logging.INFO)

    #avoid duplicate handlers
    if logger.handlers:
        return logger
    
    #file handler
    file_handler = logging.FileHandler(logfile)

    # console handler
    console_handler = logging.StreamHandler()

    #log format 
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s "
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger