import pika
import time
credentials = pika.PlainCredentials('admin', 'admin')
connection = pika.BlockingConnection(pika.ConnectionParameters(host='localhost', credentials=credentials))
channel = connection.channel()
channel.queue_declare(queue='tugas_queue')

# Send 5 events with a 1-second delay
for i in range(1, 6):
    message = f"Event Message #{i}"
    channel.basic_publish(exchange='', routing_key='tugas_queue', body=message)
    print(f" [x] Sent '{message}'")
    time.sleep(1)

connection.close()