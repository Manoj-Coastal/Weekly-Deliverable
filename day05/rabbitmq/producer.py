import pika

def send_message(msg):
    connection = pika.BlockingConnection(
        pika.ConnectionParameters("localhost")
    )
    channel = connection.channel()

    channel.queue_declare(queue="tasks")
    channel.basic_publish(
        exchange="",
        routing_key="tasks",
        body=msg
    )

    connection.close()
