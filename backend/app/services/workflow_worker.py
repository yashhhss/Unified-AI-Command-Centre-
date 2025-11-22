import asyncio
import os
import json
import uuid
import aioredis

REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")
CHANNEL = "notifications_queue"

async def get_redis():
    return await aioredis.from_url(REDIS_URL)

async def enqueue_notification(user_id, template_id, channel, variables):
    r = await get_redis()
    item = {
        "task_id": str(uuid.uuid4()),
        "user_id": user_id,
        "template_id": template_id,
        "channel": channel,
        "variables": json.dumps(variables)
    }
    await r.xadd(CHANNEL, item)
    return item["task_id"]

async def worker_loop():
    r = await get_redis()
    last_id = '$'
    while True:
        entries = await r.xread({CHANNEL: last_id}, count=10, block=5000)
        if not entries:
            await asyncio.sleep(0.5)
            continue
        for stream, messages in entries:
            for msg_id, data in messages:
                print("Processing:", data)
                last_id = msg_id
        await asyncio.sleep(0.1)

async def on_inbound(inbound_result):
    print("Inbound processed:", inbound_result)
    return True

async def start_workflow(workflow_id, user_id, variables):
    # Simplified: create instance id and return
    instance_id = str(uuid.uuid4())
    print(f"Start workflow {workflow_id} for {user_id} -> {instance_id}")
    return instance_id

if __name__ == "__main__":
    asyncio.run(worker_loop())
