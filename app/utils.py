import os
import uuid
from datetime import datetime


def generate_unique_filename(filename: str):
    """
    Generate unique filename using UUID.
    """

    extension = filename.split(".")[-1]

    unique_name = f"{uuid.uuid4().hex}_{datetime.now().strftime('%Y%m%d%H%M%S')}.{extension}"

    return unique_name


def validate_image_extension(filename: str):
    """
    Validate image file extension.
    """

    allowed_extensions = ["jpg", "jpeg", "png", "bmp", "webp"]

    extension = filename.split(".")[-1].lower()

    return extension in allowed_extensions


def create_upload_folder(folder_path: str):
    """
    Create upload folder if it does not exist.
    """

    os.makedirs(folder_path, exist_ok=True)