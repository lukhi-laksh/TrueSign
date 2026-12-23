import os
import sys
from zipfile import ZipFile
from src.logger import logging
from src.exception import CustomException
from src.configurations.tigris_syncer import TigrisSync
from src.entity.config_entity import DataInjectionConfig
from src.entity.artifact_entity import DataInjestionArtifacts

class DataInjection:
    def __init__(self, data_injection_config:DataInjectionConfig):
        self.data_injection_config = data_injection_config
        self.tigris = TigrisSync()

    def get_data_from_tigris(self) -> None:
        try:
            logging.info("Entered the get_data_from_tigris method of Data ingestion class")

            os.makedirs(self.data_injection_config.DATA_INGESTION_ARTIFACTS_DIR, exist_ok=True)

            self.tigris.sync_file_from_tigris(self.data_injection_config.BUCKET_NAME,
                                              self.data_injection_config.ZIP_FILE_NAME,
                                              self.data_injection_config.DATA_INGESTION_ARTIFACTS_DIR,)
            logging.info("Exited the get_data_from_tigris method of Data ingestion class")

        except Exception as e:
            raise CustomException(e, sys) from e

    def unzip_and_clean(self) -> None:
        logging.info("Entered the unzip and clean method of DataInjection Class")
        try:
            with ZipFile(self.data_injection_config.ZIP_FILE_PATH, 'r') as zip_ref:
                zip_ref.extractall(self.data_injection_config.DATA_INGESTION_ARTIFACTS_DIR)
            logging.info("Exited the unzip and clean method of DataInjection Class")
        except Exception as e:
            raise CustomException(e, sys) from e

    def initiate_data_injection(self) -> DataInjestionArtifacts:
        logging.info("Entered the Initiate data Injection method of DataInjection Class")
        try:
            self.get_data_from_tigris()
            logging.info('Fetched the zipped dataset from the tigris Storage Bucket')

            self.unzip_and_clean()
            logging.info('Unzipped File Fatched From the tigris Storage Bucket')

            logging.info("Deleting dataset.zip file")
            os.remove(os.path.join(self.data_injection_config.DATA_INGESTION_ARTIFACTS_DIR,
                                   self.data_injection_config.ZIP_FILE_NAME))

            data_injection_artifacts = DataInjestionArtifacts(
                dataset_path = os.path.join(self.data_injection_config.DATA_INGESTION_ARTIFACTS_DIR, "Data"))

            logging.info(f"Data Injection Artifacts: {data_injection_artifacts}")

            logging.info("Exited the Initiate data injection method of DataInjection Class")
            return data_injection_artifacts

        except Exception as e:
            raise CustomException(e, sys) from e