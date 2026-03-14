import aio_pika
import json
import os
from dotenv import load_dotenv
from utils.handlers import HANDLERS

dotenv_path = os.path.join(os.path.dirname(__file__), "../.env")
load_dotenv(dotenv_path) #! load environment variables

RABBITMQ_URL  = os.getenv("RABBITMQ_URL")
EXCHANGE_NAME = "order_events"
QUEUE_NAME = "notification_queue"

async def start_consumer():
  """
  Connects to RabbitMQ, declares the queue,
  binds it to the exchange, and starts listening.
  Runs forever until the app shuts down.
  """
  # 1. Connect — same robust connection as the publisher
  connection = await aio_pika.connect_robust(RABBITMQ_URL)
  # keep connection alive for the life of the app
  channel = await connection.channel()
  # 2. Tell RabbitMQ: only send me 1 message at a time.
  #    Process it, acknowledge it, then get the next one.
  #    Without this, RabbitMQ floods the consumer.
  await channel.set_qos(prefetch_count=1)
  # 3. Declare the same exchange the publisher uses
  exchange = await channel.declare_exchange( EXCHANGE_NAME, aio_pika.ExchangeType.TOPIC, durable=True )
  # 4. Declare the queue
  #    durable=True → queue survives RabbitMQ restart
  queue = await channel.declare_queue( QUEUE_NAME, durable=True )
  # 5. Bind queue to exchange
  #    "order.*" means: give me ALL order events
  #    you can also bind to specific keys like "order.created"
  await queue.bind(exchange, routing_key="order.*")
  print("[consumer] Waiting for order events...")
  # 6. Process each message as it arrives
  async with queue.iterator() as messages:
    async for message in messages:
      async with message.process():
          # message.process() auto-acknowledges if no exception
          # if an exception is raised → message goes back to queue
          try:
              payload     = json.loads(message.body.decode())
              routing_key = message.routing_key
              print(f"[consumer] received → {routing_key}")
              # look up the right handler
              handler = HANDLERS.get(routing_key)
              if handler:
                  await handler(payload)
              else:
                  print(f"[consumer] no handler for {routing_key} — skipping")
          except json.JSONDecodeError:
              print(f"[consumer] bad message body — skipping")