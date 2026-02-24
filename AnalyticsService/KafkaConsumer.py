from confluent_kafka import Consumer


class Kafkaconsumer:
    def __init__(self, config):
        self.conf = {
            'bootstrap.servers': config.KAFKA_BOOTSTRAP_SERVERS,
            'group.id': config.KAFKA_CONSUMER_GROUP,
            'auto.offset.reset': 'earliest'
        }

        self.consumer = Consumer(self.conf)
       
        self.consumer.subscribe([config.KAFKA_CONSUMER_TOPIC])

    def get_kafka_consumer(self):
        return self.consumer