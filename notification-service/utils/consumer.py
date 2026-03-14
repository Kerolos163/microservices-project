import aio_pika
import json
import os
import asyncio
from utils.handlers import HANDLERS

RABBITMQ_URL = os.getenv("RABBITMQ_URL", "amqp://guest:guest@rabbitmq:5672/")
EXCHANGE_NAME = "order_events"
QUEUE_NAME = "notification_queue"


async def connect_rabbitmq():
  """
  Try to connect to RabbitMQ until it becomes available.
  This avoids container startup race conditions.
  """
  while True:
      try:
          connection = await aio_pika.connect_robust(RABBITMQ_URL)
          print("[consumer] Connected to RabbitMQ")
          return connection
      except Exception:
          print("[consumer] RabbitMQ not ready, retrying in 3 seconds...")
          await asyncio.sleep(3)


async def start_consumer():
  """
  Connects to RabbitMQ, declares the queue,
  binds it to the exchange, and starts listening.
  """

  # connect with retry
  connection = await connect_rabbitmq()

  channel = await connection.channel()

  # limit unacknowledged messages
  await channel.set_qos(prefetch_count=1)

  # declare exchange
  exchange = await channel.declare_exchange(
      EXCHANGE_NAME,
      aio_pika.ExchangeType.TOPIC,
      durable=True
  )

  # declare queue
  queue = await channel.declare_queue(
      QUEUE_NAME,
      durable=True
  )

  # bind queue to exchange
  await queue.bind(exchange, routing_key="order.*")

  print("[consumer] Waiting for order events...")

  async with queue.iterator() as messages:
    async for message in messages:
      async with message.process():
          try:
              payload = json.loads(message.body.decode())
              routing_key = message.routing_key

              print(f"[consumer] received → {routing_key}")

              handler = HANDLERS.get(routing_key)

              if handler:
                  await handler(payload)
              else:
                  print(f"[consumer] no handler for {routing_key} — skipping")

          except json.JSONDecodeError:
              print("[consumer] bad message body — skipping")