from io import BytesIO
from uuid import uuid4

import boto3
from botocore.exceptions import BotoCoreError

from app.core.config import get_settings


class StorageService:
    def __init__(self) -> None:
        settings = get_settings()
        self.bucket = settings.minio_bucket
        self.client = boto3.client(
            "s3",
            endpoint_url=f"{'https' if settings.minio_secure else 'http'}://{settings.minio_endpoint}",
            aws_access_key_id=settings.minio_access_key,
            aws_secret_access_key=settings.minio_secret_key,
        )
        self._ensure_bucket()

    def _ensure_bucket(self) -> None:
        try:
            self.client.head_bucket(Bucket=self.bucket)
        except BotoCoreError:
            self.client.create_bucket(Bucket=self.bucket)
        except Exception:
            self.client.create_bucket(Bucket=self.bucket)

    def upload_bytes(
        self,
        file_name: str,
        data: bytes,
        content_type: str = "application/octet-stream",
    ) -> str:
        object_key = f"uploads/{uuid4().hex}-{file_name}"
        self.client.upload_fileobj(
            BytesIO(data),
            self.bucket,
            object_key,
            ExtraArgs={"ContentType": content_type},
        )
        return object_key
