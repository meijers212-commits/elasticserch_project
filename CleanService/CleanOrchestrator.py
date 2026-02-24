from CleanConfig import KafkaConfig
from KafkaConsumer import Kafkaconsumer 
from KafkaPublisher import KafkaPublisher
from TextCleaner import TextCleaner
import json

config = KafkaConfig()

kafka_service = Kafkaconsumer(config)

consumer = kafka_service.get_kafka_consumer()

publisher = KafkaPublisher(config)

cleaner = TextCleaner()

print("Waiting for messages...")

try:
    while True:
      
        msg = consumer.poll(1.0)

        if msg is None:
            continue
        if msg.error():
            print(f"Consumer error: {msg.error()}")
            continue

        
        data = json.loads(msg.value().decode('utf-8'))
        
        raw_text = data.get('raw_text', '') 
        clean_text = cleaner.clean_text(raw_text)
        
        
        data['clean_text'] = clean_text
        publisher.publish(data)
        
        print(f"Processed & Published ID: {data.get('image_id')}")

except KeyboardInterrupt:
    print("Stopping...")
finally:
    
    consumer.close()
    publisher.flush()