import os
import sys
import torch
from src.logger import logging
from torchvision import datasets
from torchvision import transforms as T
from src.exception import CustomException
from src.utils.main_utils import save_object
from src.entity.config_entity import DataTransformationConfig
from src.entity.artifact_entity import DataInjestionArtifacts

class DataTransformation:
    def __init__(self, data_tranformation_config, data_injection_artifacts: DataInjestionArtifacts):
        self.data_transformation_config = data_tranformation_config
        self.data_ingestion_artifact = data_injection_artifacts
        self.std = self.data_transformation_config.STD
        self.mean = self.data_transformation_config.MEAN
        self.img_size = self.data_transformation_config.IMG_SIZE
        self.degree_n = self.data_transformation_config.DEGREE_N
        self.degree_p = self.data_transformation_config.DEGREE_P
        self.train_ratio = self.data_transformation_config.TRAIN_RATIO
        self.valid_ratio = self.data_transformation_config.VALID_RATIO

    def get_transform_data(self):
        try:
            logging.info("Entered the get_transform_data method of Data transformation class")

            data_transform = T.Compose([
                T.Resize(size=(self.img_size, self.img_size)),
                T.RandomRotation(degrees=(self.degree_n, self.degree_p)),
                T.ToTensor(),
                T.Normalize(self.mean, self.std)
            ])

            logging.info("Exited the get_transform_data method of Data transformation class")
            return data_transform

        except Exception as e:
            raise CustomException(e, sys) from e







