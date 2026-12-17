import logging
import os

from datetime import datetime

lof_file_name = f"{datetime.now().strftime('%d_%m_%Y_%H_%M_%S')}.log"

os.makedirs(os.path.join(os.getcwd(), "logs"), exist_ok=True)

logs_dir_path = os.path.join(os.getcwd(), 'logs')

LOG_FILE_PATH = os.path.join(logs_dir_path, lof_file_name)


logging.basicConfig(
    filename=LOG_FILE_PATH,
    format="[%(asctime)s] %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)