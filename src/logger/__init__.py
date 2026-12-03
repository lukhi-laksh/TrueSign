import logging
import os

from datetime import datetime

LOF_FILE_NAME = f"{datetime.now().strftime('%d_%m_%y_%h_%m_%s')}.log"
os.makedirs(os.path.join(os.getcwd(), "logs"), exist_ok=True)

logs_dir_path = os.path.join(os.getcwd(), "logs")
log_file_path = os.path.join(logs_dir_path, LOF_FILE_NAME)

logging.basicConfig(
    filename=log_file_path,
    formet="[%(asctime)s] %(name)s - %(levelname)s - %(message)s",
    level=logging.info
)