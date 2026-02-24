import json
from confluent_kafka import Producer

class KafkaPublisher:
    def __init__(self, bootstrap_servers, topic):
        self.topic = topic
        conf = {
            'bootstrap.servers': bootstrap_servers,
            'client.id': 'ingestion-service'
        }
        self.producer = Producer(conf)

    def delivery_report(self, err, msg):
    
        if err is not None:
            print(f" Message delivery failed: {err}")
        else:
            print(f" Message delivered to {msg.topic()} [{msg.partition()}]")

    def publish(self, payload):
        try:
          
            payload = json.dumps(payload).encode('utf-8')
            
            
            self.producer.produce(
                self.topic, 
                value=payload, 
                callback=self.delivery_report
            )
            
           
            self.producer.poll(0) 
            
        except Exception as e:
            print(f" KafkaPublisher Error: {e}")

    def flush(self):
        self.producer.flush()