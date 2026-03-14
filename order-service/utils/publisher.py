import aio_pika
import json
from dotenv import load_dotenv
import os

dotenv_path = os.path.join(os.path.dirname(__file__), "../.env")
load_dotenv(dotenv_path) #! load environment variables

RABBITMQ_URL = os.getenv("RABBITMQ_URL")
EXCHANGE_NAME = "order_events"

async def publish_event(routing_key: str, payload: dict) -> None:
  """
  Call this function any time something happens to an order.
  routing_key → what happened:  "order.created" / "order.cancelled"
  payload     → the data:       {"order_id": 1, "user_id": 2, ...}
  """
  connection = await aio_pika.connect_robust(RABBITMQ_URL)

  async with connection:
    channel = await connection.channel()
    exchange = await channel.declare_exchange(
      EXCHANGE_NAME,
      aio_pika.ExchangeType.TOPIC,
      durable=True,
    )
    message = aio_pika.Message(
      body=json.dumps(payload).encode(),
      content_type="application/json",
      delivery_mode=aio_pika.DeliveryMode.PERSISTENT,
    )
    await exchange.publish(message, routing_key=routing_key)