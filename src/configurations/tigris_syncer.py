import os
import sys
import boto3
from src.logger import logging
from src.exception import CustomException

class TigrisSync:
    def sync_file_from_tigris(self, tigris_bucket_url, filename, destination):
        try:
            os.makedirs(destination, exist_ok=True)

            s3 = boto3.client(
                "s3",
                endpoint_url="https://t3.storage.dev",
                aws_access_key_id=os.getenv("TIGRIS_ACCESS_KEY"),
                aws_secret_access_key=os.getenv("TIGRIS_SECRET_KEY"),
                region_name="auto"
            )

            s3.download_file(
                tigris_bucket_url,
                filename,
                os.path.join(destination, os.path.basename(filename))
            )

            logging.info(f"File Downloaded Successfully: {filename}")

        except Exception as e:
            raise CustomException(e, sys)


    def sync_file_to_tigris(self, tigris_bucket_url, filepath):
        try:
            s3 = boto3.client(
               "s3",
               endpoint_url="https://t3.storage.dev",
               aws_access_key_id=os.getenv("TIGRIS_ACCESS_KEY"),
               aws_secret_access_key=os.getenv("TIGRIS_SECRET_KEY"),
               region_name="auto"
            )
    
            filename = os.path.basename(filepath)
    
            s3.upload_file(
                filepath,
                tigris_bucket_url,
                filename
            )
    
            logging.info(f"File Uploaded Successfully: {filename}")
    
        except Exception as e:
            raise CustomException(e, sys)