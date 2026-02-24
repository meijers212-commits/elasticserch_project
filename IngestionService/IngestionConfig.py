import os

class IngestionConfig:
    FOLDER_PATH = os.getenv('FOLDER_PATH', r'data\tweet_images')
    KAFKA_SERVERS = os.getenv('KAFKA_SERVERS', 'localhost:9092')
    KAFKA_TOPIC = os.getenv('KAFKA_TOPIC', 'RAW')
    MONGO_LOADER_URL = os.getenv('MONGO_LOADER_URL', 'http://localhost:8001')
    SUPPORTED_FORMATS = ('.png', '.jpg', '.jpeg')
    