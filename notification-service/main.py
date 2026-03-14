import asyncio
from utils import start_consumer

async def main():
  await start_consumer()

try:
    asyncio.run(main())
except KeyboardInterrupt:
    print("[main] shutting down cleanly...")