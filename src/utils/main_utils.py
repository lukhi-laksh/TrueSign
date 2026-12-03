import os
import sys
import logging
import dill
from src.exception import CustomException


def save_object(file_path: str, obj: object) -> None:
    logging.info("Entered the save_object method of utils")

    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)

        with open(file_path, "wb") as file_obj:
            dill.dump(obj, file_obj)

        logging.info("Exited the save_object method of utils")

    except Exception as e:
        raise CustomException(e, sys) from e




def load_object(file_path: str) -> object:
    logging.info("Entered the load_object method of utils")

    try:
        with open(file_path, "rb") as file_obj:
            obj = dill.load(file_obj)

        logging.info("Exited the load_object method of utils")

        return obj

    except Exception as e:
        raise CustomException(e, sys) from e



import base64
import logging
import sys
from src.exception import CustomException


def image_to_base64(image):
    try:
        logging.info("Entered the image_to_base64 method of utils")

        with open(image, "rb") as image_file:
            my_string = base64.b64encode(image_file.read())

        logging.info("Exited the image_to_base64 method of utils")

        return my_string

    except Exception as e:
        raise CustomException(e, sys) from e



import yaml
import sys
from src.exception import CustomException


def read_yaml_file(file_path: str) -> dict:
    try:
        with open(file_path, 'rb') as yaml_file:
            return yaml.safe_load(yaml_file)

    except Exception as e:
        raise CustomException(e, sys) from e
