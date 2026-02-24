import os

class KafkaConfig:
    
    def __init__(self):

        self.KAFKA_BOOTSTRAP_SERVERS = os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092')
        self.KAFKA_CONSUMER_TOPIC = os.getenv('KAFKA_TOPIC', 'RAW')
        self.KAFKA_CONSUMER_GROUP = os.getenv('KAFKA_GROUP_ID', 'image_processor_group')
        self.KAFKA_PUBLISHER_TOPIC = os.getenv('KAFKA_PUBLISHER_TOPIC', 'CLEAN')

