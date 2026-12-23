import os
import torch
from datetime import datetime

CONFIG_PATH: str = os.path.join(os.getcwd(), 'config', 'config.yaml')
TIMESTAMP: str = datetime.now().strftime("%d_%m_%Y_%H_%M_%S")
ARTIFACTS_DIR = os.path.join("artifacts", TIMESTAMP)
use_cuda = torch.cuda.is_available()
DEVICE = torch.device('cuda:0' if use_cuda else 'cpu')
DATA_INGESTION_ARTIFACTS_DIR = 'DataInjectionArtifacts'

APP_HOST = "0.0.0.0"
APP_PORT = 8000

DATA_TRANSFORMATION_ARTIFACTS_DIR = 'DataTransformationArtifacts'
DATA_TRANSFORMATION_TRAIN_FILE_NAME = "train_transformed.pkl"
DATA_TRANSFORMATION_VALID_FILE_NAME = "valid_transformed.pkl"
DATA_TRANSFORMATION_TEST_FILE_NAME = "test_transformed.pkl"

MODEL_TRAINER_ARTIFACTS_DIR = "ModelTrainerArtifacts"
TRAINED_MODEL_PATH = "model.pt"

MODEL_NAME = "model.pt"
BEST_MODEL_DIR = "best_model"
MODEL_EVALUATION_ARTIFACTS_DIR = "ModelEValuationArtifacts"

LABEL_NAME = ['Forged', 'Original']