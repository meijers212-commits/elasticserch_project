import json
from confluent_kafka import Producer
from CleanConfig import KafkaConfig

class KafkaPublisher:

    def __init__(self, config):

        self.topic = config.KAFKA_PUBLISHER_TOPIC

        self.conf = {
            'bootstrap.servers': config.KAFKA_BOOTSTRAP_SERVERS
        }

        self.producer = Producer(self.conf)

    def publish(self, payload):
        try:
            
            payload_bytes = json.dumps(payload).encode('utf-8')

            self.producer.produce(self.topic, value=payload_bytes)

            self.producer.poll(0) 

        except Exception as e:

            print(f" KafkaPublisher Error: {e}")

    def flush(self):
        self.producer.flush()