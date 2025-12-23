import pika

def callback(ch, method, properties, body):
    print("Task received:", body.decode())

connection = pika.BlockingConnection(
    pika.ConnectionParameters("localhost")
)
channel = connection.channel()

channel.queue_declare(queue="tasks")
channel.basic_consume(
    queue="tasks",
    on_message_callback=callback,
    auto_ack=True
)

print("Waiting for tasks...")
channel.start_consuming()
