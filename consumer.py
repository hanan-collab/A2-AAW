import pika
credentials = pika.PlainCredentials('admin', 'admin') # Or your chosen user
connection = pika.BlockingConnection(pika.ConnectionParameters(host='localhost', credentials=credentials))
channel = connection.channel()
channel.queue_declare(queue='tugas_queue')
def callback(ch, method, properties, body):

    print(f" [x] Received and processed: {body.decode()}")

channel.basic_consume(queue='tugas_queue', on_message_callback=callback, auto_ack=True)

print(' [*] Waiting for messages. To exit press CTRL+C')

channel.start_consuming()