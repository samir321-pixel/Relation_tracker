"""This module provides a service for uploading and downloading files from an S3 bucket."""

import io
import os
import typing
from typing import BinaryIO
from urllib.parse import quote, unquote, urljoin

import boto3
import pandas as pd
import requests
from botocore.client import BaseClient, Config
from botocore.signers import CloudFrontSigner
from common.enums import StorageObjectExtensionEnum
from common.logger import BaseLogger
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from dateutil.relativedelta import relativedelta
from django.utils import timezone


class StorageService:
    """This class provides a service for uploading and downloading files from an S3 bucket."""

    def __init__(self) -> None:
        """
        Initialize the StorageService with a logger.

        Args:
            None

        Returns:
            None
        """
        self.logger = BaseLogger(instance=self)

    @staticmethod
    def _get_aws_client(service_name: str, **kwargs: dict) -> BaseClient:
        """
        Get an AWS client for the given service name, with the s3 signature version set to s3v4.

        Args:
            service_name (str): The name of the AWS service to get a client for.
            **kwargs (dict): Additional keyword arguments to pass to boto3.client.

        Returns:
            BaseClient: A boto3 client for the given service name.
        """
        config = StorageService._get_s3_signature_version_config()
        return boto3.client(service_name, config=config)

    @staticmethod
    def generate_pre_signed_url_put(
        key: str, bucket_name: str, expires_in: int = 300, **kwargs: dict
    ) -> str:
        """
        Generate a pre-signed URL to put an object into an S3 bucket.

        Args:
            key (str): The name of the object in the S3 bucket.
            bucket_name (str): The name of the S3 bucket.
            expires_in (int, optional): The number of seconds until the pre-signed URL expires. Defaults to 300.
            **kwargs (dict): Additional keyword arguments to pass to boto3.client.

        Returns:
            str: The pre-signed URL to put an object into the S3 bucket.
        """
        s3_client = StorageService._get_aws_client("s3", **kwargs)
        url = s3_client.generate_presigned_url(
            "get_object",
            params={
                "Bucket": bucket_name,
                "Key": unquote(key),
            },
            ExpiresIn=expires_in,
        )
        return url

    @staticmethod
    def rsa_signer(message: str) -> str:
        """
        Sign a message with the RSA private key for CloudFront.

        Args:
            message (str): The message to sign.

        Returns:
            str: The signed message.
        """
        cdn_private_key = "private key here"  # settings.PRIVATE_KEY_CDN #TODO
        cdn_private_key = cdn_private_key.replace("\\n", "\n")
        converted_private_key = cdn_private_key.encode("UTF-8")
        key = serialization.load_pem_private_key(
            converted_private_key, password=None, backend=default_backend()
        )
        return key.sign(message, padding.PKCS1v15(), hashes.SHA256())

    @staticmethod
    def generate_permanent_signed_url_get(key: str, unquote_key: bool = True) -> str:
        """
        Generate a permanent signed URL to get an object from an S3 bucket via CloudFront.

        Args:
            key (str): The name of the object in the S3 bucket.
            unquote_key (bool, optional): Whether to unquote the key. Defaults to True.

        Returns:
            str: The permanent signed URL to get an object from the S3 bucket via CloudFront.
        """
        cdn_key_id = "cdn_key_id"  # TODO: settings.cdn_key_id
        expires = timezone.now() + relativedelta(
            years=int(2)
        )  # TODO: settings.CLOUDFRONT_EXPIRY_YEARS
        if unquote_key:
            key = unquote(key).replace("/", "")
        else:
            key = quote(key)
        cloudfront_signer = CloudFrontSigner(cdn_key_id, StorageService.rsa_signer)
        signed_url = cloudfront_signer.generate_presigned_url(
            url=urljoin("url_here", key),  # settings.CDN_WRITABLE_DOMAIN
            data_less_than=expires,
        )
        return signed_url

    @staticmethod
    def copy_object(
        source_bucket: str,
        source_key: str,
        destination_bucket: str,
        destination_key: str,
        content_type: str = None,
    ) -> None:
        """
        Copy an object from one S3 bucket to another.

        Args:
            source_bucket (str): The name of the source S3 bucket.
            source_key (str): The name of the object in the source S3 bucket.
            destination_bucket (str): The name of the destination S3 bucket.
            destination_key (str): The name of the object in the destination S3 bucket.
            content_type (str, optional): The content type of the object. Defaults to None.
        """
        s3 = StorageService._get_aws_client("s3")
        copy_source = {
            "Bucket": source_bucket,
            "Key": unquote(source_key).replace("%", ""),
        }
        s3.copy_object(
            CopySource=copy_source,
            Bucket=destination_bucket,
            Key=unquote(destination_key),
            **{"ContentType": content_type} if content_type else {},
        )

    @staticmethod
    def put_object(
        body: [BinaryIO, str],
        bucket_name: str,
        key: str,
        content_type: str = None,
        **kwargs: dict,
    ) -> str:
        """
        Upload an object to an S3 bucket.

        Args:
            body (Union[BinaryIO, str]): The body of the object to upload.
            bucket_name (str): The name of the S3 bucket to upload the object to.
            key (str): The name of the object in the S3 bucket.
            content_type (str, optional): The content type of the object. Defaults to None.
            **kwargs (dict): Additional keyword arguments to pass to boto3.client.

        Returns:
            str: The URL of the uploaded object.
        """
        s3 = StorageService._get_aws_client("s3", **kwargs)
        key = unquote(key)
        response = s3.put_object(
            Body=body,
            Bucket=bucket_name,
            Key=key,
            **{"ContentType": content_type} if content_type else {},
        )
        if response.get("ResponseMetadata", {}).get("HTTPStatusCode") == 200:
            return f"s3//{bucket_name}/{key}"

    @staticmethod
    def download_object(bucket_name: str, key: str, target: str, **kwargs: dict) -> str:
        """Download an object from an S3 bucket to a local target.

        Args:
            bucket_name (str): The name of the S3 bucket to download the object from.
            key (str): The name of the object in the S3 bucket.
            target (str): The local path to download the object to.
            **kwargs (dict): Additional keyword arguments to pass to boto3.client.

        Returns:
            str: The local path the object was downloaded to.
        """
        s3 = StorageService._get_aws_client("s3", **kwargs)
        return s3.download_file(bucket_name, key, target)

    @staticmethod
    def _get_s3_signature_version_config() -> Config:
        """
        Get a Config object with the signature version set to s3v4.

        The signature version of the S3 client is set to s3v4 to ensure that
        the client uses the latest signature version.

        Returns:
            Config: A Config object with the signature version set to s3v4.
        """
        return Config(signature_version="s3v4")

    @staticmethod
    def get_object(bucket_name: str, key: str, **kwargs: dict) -> bytes:
        """Download an object from an S3 bucket as bytes.

        Args:
            bucket_name (str): The name of the S3 bucket to download the object from.
            key (str): The name of the object in the S3 bucket.
            **kwargs (dict): Additional keyword arguments to pass to boto3.client.

        Returns:
            bytes: The contents of the object as bytes.
        """
        s3 = StorageService._get_aws_client("s3", **kwargs)
        obj = s3.get_object(Bucket=bucket_name, Key=unquote(key))
        return obj

    @staticmethod
    def delete_object(bucket_name: str, key: str, **kwargs: dict) -> None:
        """Delete an object from an S3 bucket.

        Args:
            bucket_name (str): The name of the S3 bucket to delete the object from.
            key (str): The name of the object in the S3 bucket.
            **kwargs (dict): Additional keyword arguments to pass to boto3.client.
        """
        s3 = StorageService._get_aws_client("s3", **kwargs)
        s3.delete_object(Bucket=bucket_name, Key=key)

    @staticmethod
    def is_object_exist(bucket_name: str, key: str, **kwargs: dict) -> bool:
        """
        Check if an object exists in an S3 bucket.

        Args:
            bucket_name (str): The name of the S3 bucket to check the object in.
            key (str): The name of the object in the S3 bucket.
            **kwargs (dict): Additional keyword arguments to pass to boto3.client.

        Returns:
            bool: Whether the object exists in the S3 bucket.
        """
        s3 = StorageService._get_aws_client("s3", **kwargs)
        response = s3.list_objects(Bucket=bucket_name, Prefix=key)
        return "Contents" in response

    @staticmethod
    def get_content_type_by_img_name(img_name: str) -> str:
        """
        Get the content type for an image given its name.

        Args:
            img_name (str): The name of the image.

        Returns:
            str: The content type of the image.
        """
        ext = img_name.split(".")[-1]
        if ext.lower() == "jpg":
            return "image/jpeg"
        return f"image/{ext}"

    @classmethod
    def download_and_put_image_in_s3(
        cls,
        image_url: str,
        bucket_name: str,
        path_prefix: str,
    ) -> str:
        """
        Download an image from a given URL and saves it to an S3 bucket.

        Args:
            image_url (str): The URL of the image to download.
            bucket_name (str): The name of the S3 bucket to save the image to.
            path_prefix (str): The prefix path in the S3 bucket to save the image under.

        Returns:
            str: The permanent signed URL of the saved image in the S3 bucket.
        """
        filename = image_url.split("/")[-1]
        response = requests.get(image_url, stream=True)
        s3_upload_path = os.path.join(path_prefix, "images", filename)
        content_type = cls.get_content_type_by_img_name(filename)
        StorageService.put_object(
            body=response.content,
            bucket_name=bucket_name,
            key=s3_upload_path,
            content_type=content_type,
        )
        return_url = cls.generate_permanent_signed_url_get(key=s3_upload_path)
        StorageService().logger.log_function_entry(
            "Image saved successfully.", arguments={"s3_upload_path": s3_upload_path}
        )
        return return_url

    @classmethod
    def sync_dir(
        cls,
        path: str,
        bucket: str,
        path_prefix: str,
        formats: typing.List[str] = ("png", "jpeg", "jpg"),
    ) -> dict[str, str]:
        """
        Upload all images from a local directory to an S3 bucket, generating a CDN URL for each.

        Iterates through the specified directory, filters files by their extension, uploads
        each image to the S3 bucket at the specified path, and retrieves a CDN URL for access.

        Args:
            path (str): The local directory path containing images to upload.
            bucket (str): The name of the S3 bucket to upload images to.
            path_prefix (str): The prefix path in the S3 bucket to upload images under.
            formats (List[str], optional): A list of image file extensions to filter by. Defaults to ["png", "jpeg", "jpg"].

        Returns:
            dict[str, str]: A dictionary mapping the local image filename (with 'images/' prefix) to its corresponding CDN URL.
        """
        path_dict = {}
        for filename in os.listdir(path):
            if filename.split(".")[-1].lower() in formats:
                s3_upload_path = os.path.join(path_prefix, "images", filename)
                with open(os.path.join(path, filename), "rb") as image:
                    content_type = cls.get_content_type_by_img_name(filename)
                    StorageService.put_object(
                        body=image,
                        bucket_name=bucket,
                        key=s3_upload_path,
                        content_type=content_type,
                    )
                cdn_url = cls.generate_permanent_signed_url_get(key=s3_upload_path)
                path_dict[f"images/{filename}"] = cdn_url
        return path_dict

    @staticmethod
    def move_object(
        source_bucket: str,
        source_key: str,
        destination_bucket: str,
        destination_key: str,
    ) -> None:
        """
        Move an object from one bucket to another.

        Args:
            source_bucket (str): The source bucket name.
            source_key (str): The source object key.
            destination_bucket (str): The destination bucket name.
            destination_key (str): The destination object key.
        """
        s3 = StorageService._get_aws_client("s3")
        copy_source = {"Bucket": source_bucket, "Key": source_key}
        s3.copy_object(
            CopySource=copy_source, Bucket=destination_bucket, Key=destination_key
        )
        s3.delete_object(Bucket=source_bucket, Key=source_key)

    @staticmethod
    def read_file(bucket_name: str, key: str, nrows: int = None) -> pd.DataFrame:
        """
        Read a file from an S3 bucket into a pandas DataFrame.

        Args:
            bucket_name (str): The name of the S3 bucket to read the file from.
            key (str): The key of the file to read in the S3 bucket.
            nrows (int, optional): The number of rows to read from the file. Defaults to None.

        Returns:
            pd.DataFrame: The DataFrame containing the contents of the file.
        """
        file = StorageService.get_object(bucket_name, key)
        if file:
            file_content = io.BytesIO(file["Body"].read())
            file_extension = key.split(".")[-1]
            if file_extension == StorageObjectExtensionEnum.CSV.value:
                df = pd.read_csv(file_content, nrows=nrows)
            elif file_extension == StorageObjectExtensionEnum.EXCEL.value:
                df = pd.read_excel(
                    file_content, engine="openpyxl", nrows=nrows, dtype=str
                )
            elif file_extension == StorageObjectExtensionEnum.TSV.value:
                df = pd.read_csv(file_content, sep="\t", nrows=nrows, dtype=str)
            elif file_extension == StorageObjectExtensionEnum.TXT.value:
                df = pd.read_csv(file_content, nrows=nrows, sep="\t", dtype=str)
                if df.shape[1] > 1:
                    return df
                file_content.seek(0)
                return pd.read_csv(file_content, nrows=nrows, dtype=str)

    @staticmethod
    def list_objects(bucket_name: str, key: str, **kwargs: dict) -> typing.Generator:
        """
        Yield a list of object keys in an S3 bucket that match the given prefix.

        Args:
            bucket_name (str): The name of the S3 bucket to list objects in.
            key (str): The prefix in the S3 bucket to match objects against.
            **kwargs (dict): Additional keyword arguments to pass to boto3.client.

        Yields:
            str: The object key of the next matching object in the S3 bucket.
        """
        s3 = StorageService._get_aws_client("s3", **kwargs)
        response = s3.list_objects(Bucket=bucket_name, Prefix=key)
        for content in response.get("Contents", []):
            yield content.get("Key")

    @staticmethod
    def get_meta_data(bucket_name: str, key: str, **kwargs: dict) -> dict:
        """
        Get metadata for an object in an S3 bucket.

        Args:
            bucket_name (str): The name of the S3 bucket to get metadata for.
            key (str): The object key in the S3 bucket to get metadata for.
            **kwargs (dict): Additional keyword arguments to pass to boto3.client.

        Returns:
            dict: A dictionary of the object metadata.
        """
        s3 = StorageService._get_aws_client("s3", "**kwargs")
        response = s3.head_object(Bucket=bucket_name, Key=key)
        return response

    @staticmethod
    def sync_location(
        bucket: str, source_key: str, destination_key: str, **kwargs: dict
    ) -> typing.List(str):
        """
        Sync all objects in a source prefix to a destination prefix in an S3 bucket.

        Args:
            bucket (str): The name of the S3 bucket to sync objects in.
            source_key (str): The source prefix in the S3 bucket.
            destination_key (str): The destination prefix in the S3 bucket.
            **kwargs (dict): Additional keyword arguments to pass to boto3.client.

        Returns:
            List[str]: A list of the destination object keys.
        """
        source_keys = [a for a in StorageService.list_objects(bucket, source_key)]
        destination_keys = [a.replace(source_key, destination_key) for a in source_keys]

        for i in range(len(destination_keys)):
            s3 = StorageService._get_aws_client("s3")
            copy_source = {"Bucket": bucket, "Key": source_keys[i]}
            s3.copy_object(
                CopySource=copy_source, Bucket=bucket, Key=destination_keys[i]
            )
        return destination_keys

    @staticmethod
    def upload_file(
        file: io.BytesIO, bucket_name: str, key: str, **kwargs: dict
    ) -> str:
        """
        Upload a file to S3 and returns the S3 URL of the uploaded file.

        Args:
            file (io.BytesIO): The file to be uploaded.
            bucket_name (str): The name of the S3 bucket to upload to.
            key (str): The object key in the S3 bucket.
            **kwargs (dict): Additional keyword arguments to pass to boto3.client.

        Returns:
            str: The S3 URL of the uploaded file.
        """
        s3 = StorageService._get_aws_client("s3", **kwargs)
        response = s3.upload_file(file, bucket_name, key)
        if not response:
            return f"s3://{bucket_name}/{key}"
