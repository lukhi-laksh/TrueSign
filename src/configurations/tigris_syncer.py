import os
import sys
import boto3
from src.exception import CustomException


class TigrisSync:

    def sync_file_from_tigris(self, bucket_name, filename, destination):

        """
        bucket_name : Tigris bucket name
        filename    : Local file path
        destination : Where to store the file in Tigris
        """

        try:
            s3 = boto3.client(
                "s3",
                endpoint_url="https://t3.storage.dev",
                aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
                aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
                region_name="auto"
            )

            s3.upload_file(
                filename,
                bucket_name,
                destination
            )

        except Exception as e:
            raise CustomException(e, sys)