import os
import sys
from src.logger import logging
from src.exception import CustomException
from src.components.data_injection import DataInjection
from src.entity.config_entity import DataInjectionConfig
from src.entity.artifact_entity import DataInjestionArtifacts

class TrainingPipeline:
    def __init__(self):
        self.data_injection_config = DataInjectionConfig()

    def start_data_injection(self) -> DataInjestionArtifacts:
        logging.info("Entered the Start Data Injection Method of Training Pipeline Class")
        try:
            logging.info("Getting the Dataset fromt the Tigris Storage Bucket")
            data_injection = DataInjection(
                data_injection_config=self.data_injection_config)

            data_injection_artifacts = data_injection.initiate_data_injection()
            logging.info("Got the dataset from the Tigris Cloud")
            logging.info("Exited the start data Injection Method of Training Pipeline Class")
            return data_injection_artifacts
        except Exception as e:
            raise CustomException(e, sys) from e

    def run_pipeline(self) -> None:
        logging.info("Entered the run_pipeline method of Training Pipeline Class")
        try:
            data_injection_artifacts = self.start_data_injection()
        except Exception as e:
            raise CustomException(e, sys) from e
