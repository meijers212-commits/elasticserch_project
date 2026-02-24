import os
from IngestionConfig import IngestionConfig
from OCREngine import OCREngine
from MetadataExtractor import MetadataExtractor
from MongoLoaderClient import MongoLoaderClient
from KafkaPublisher import KafkaPublisher

class IngestionOrchestrator:
    def __init__(self):
        self.config = IngestionConfig()
        self.ocr_engine = OCREngine()
        self.metadata_extractor = MetadataExtractor()
        self.mongo_loader_client = MongoLoaderClient(self.config.MONGO_LOADER_URL)
        self.kafka_publisher = KafkaPublisher(self.config.KAFKA_SERVERS, self.config.KAFKA_TOPIC)

    def run(self):
        if not os.path.exists(self.config.FOLDER_PATH):
            print(f"Error: Folder {self.config.FOLDER_PATH} not found.")
            return

        for file in os.listdir(self.config.FOLDER_PATH):
            if file.lower().endswith(self.config.SUPPORTED_FORMATS):
                file_path = os.path.join(self.config.FOLDER_PATH, file)
                print(f"Processing: {file}")

                metadata = self.metadata_extractor.extract(file_path)

                raw_text = self.ocr_engine.extract_text(file_path)

                with open(file_path, 'rb') as f:
                    binary_data = f.read()
                self.mongo_loader_client.upload_binary(binary_data, file)

                kafka_payload = {
                    "image_id": metadata["image_id"],
                    "raw_text": raw_text,
                    "metadata": metadata
                }
                self.kafka_publisher.publish(kafka_payload)

        self.kafka_publisher.flush()