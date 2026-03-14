import json

# ─────────────────────────────────────────────────
# Each function receives the raw message body (dict)
# and decides what to do with it.
#
# Right now: print to console.
# Later:     swap print() for send_email() / send_sms()
# ─────────────────────────────────────────────────

async def handle_order_created(payload: dict):
    order_id = payload.get("order_id")
    user_id  = payload.get("user_id")
    total    = payload.get("total")

    # TODO: replace with real email later
    print(f"[notification] Order created!")
    print(f"               order_id = {order_id}")
    print(f"               user_id  = {user_id}")
    print(f"               total    = {total}")


async def handle_order_cancelled(payload: dict):
    order_id = payload.get("order_id")
    user_id  = payload.get("user_id")

    print(f"[notification] Order cancelled!")
    print(f"               order_id = {order_id}")
    print(f"               user_id  = {user_id}")


async def handle_order_shipped(payload: dict):
    order_id = payload.get("order_id")

    print(f"[notification] Order shipped!")
    print(f"               order_id = {order_id}")


async def handle_order_updated(payload: dict):
    order_id = payload.get("order_id")

    print(f"[notification] Order updated!")
    print(f"               order_id = {order_id}")


# ─────────────────────────────────────────────────
# Router — maps routing_key → handler function
# Add a new event? Just add one line here.
# ─────────────────────────────────────────────────
HANDLERS = {
    "order.created":   handle_order_created,
    "order.cancelled": handle_order_cancelled,
    "order.shipped":   handle_order_shipped,
    "order.updated":   handle_order_updated,
}