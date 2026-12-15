import os
from src.logger import logging
import dill
from exception import CustomException
import sys
import base64

def save_object(file_path:str, obj: object) -> None:
    logging.info("Entered The Save_object method of Utils")
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "wb") as file_obj:
            dill.dump(obj, file_obj)
        logging.info("Exited The Save_object method of Utils")
    except Exception as e:
        raise CustomException(e, sys) from e

def load_object(file_path: str) -> object:
    logging.info("Enter the load_object method of Utils")
    try:
        with open(file_path, "rb") as file_obj:
            obj = dill.load(file_obj)
        logging.info("Exited the load object method of Utils")
        return obj
    except CustomException as e:
        raise CustomException(e, sys) from e


def image_to_base64(image):
    try:
        logging.info("Entered The Image to Base64 Method of Utils")
        with open(image, "rb") as img_file:
            my_string = base64.b64encode(img_file.read())
        logging.info("Exited the Image to base64 Method of Utils")
        return my_string
    except CustomException as e:
        raise CustomException(e, sys) from e