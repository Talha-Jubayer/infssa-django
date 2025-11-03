from storages.backends.s3boto3 import S3Boto3Storage
from django.conf import settings

class StaticStorage(S3Boto3Storage):
    """
    Custom storage class for managing static files in DigitalOcean Space.
    """
    location = 'static'  # Folder in the bucket where static files will be stored
    default_acl = 'public-read'  # Make static files publicly accessible
    file_overwrite = True  # Allow overwriting of existing files
    # custom_domain = f'{settings.AWS_STORAGE_BUCKET_NAME}.{settings.AWS_S3_ENDPOINT_URL}'

class MediaStorage(S3Boto3Storage):
    """f
    Custom storage class for managing media files (user uploads) in DigitalOcean Space.
    """
    location = 'media'  # Folder in the bucket where media files will be stored
    default_acl = 'public-read'  # Make media files publicly accessible
    file_overwrite = False  # Prevent overwriting of existing files
    # custom_domain = f'{settings.AWS_STORAGE_BUCKET_NAME}.{settings.AWS_S3_ENDPOINT_URL}'
