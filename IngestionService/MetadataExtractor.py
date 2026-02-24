import cv2
import os
from uuid import uuid1

class MetadataExtractor:
    @staticmethod
    def extract(file_path):
        image = cv2.imread(file_path)
        height, width, channels = (0, 0, 0)
        if image is not None:
            height, width, channels = image.shape
            
        return {
            "image_id": str(uuid1()),
            "file_size_bytes": os.path.getsize(file_path),
            "width": width,
            "height": height,
            "channels": channels,
            "format": os.path.splitext(file_path)[1][1:].upper()
        }