"""CoAP ex4: status read + temperature observe client."""

import asyncio
from aiocoap import Context, Message, Code


async def main():
    context = await Context.create_client_context()

    status_req = Message(code=Code.GET, uri="coap://127.0.0.1:5683/line/status")
    status_res = await context.request(status_req).response
    print("Line status:", status_res.payload.decode())

    temp_req = Message(code=Code.GET, uri="coap://127.0.0.1:5683/line/temperature")
    temp_req.opt.observe = 0
    observation = context.request(temp_req)
    async for message in observation.observation:
        print("Temperature update:", message.payload.decode())


if __name__ == "__main__":
    asyncio.run(main())
