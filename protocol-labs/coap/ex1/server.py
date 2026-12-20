"""CoAP example 1: POST server that logs payload formats."""

import asyncio
import logging
from aiocoap import resource, Context, Message
from aiocoap.numbers.codes import Code

logging.basicConfig(level=logging.INFO)


class MyResource(resource.Resource):
    async def render_post(self, request):
        try:
            payload = request.payload
            logging.info(f"Message received: {request}")
            logging.info(f"Payload (bytes): {payload}")
            logging.info(f'Payload (string): {payload.decode("utf-8")}')
            logging.info(f"Payload (hexadecimal): {payload.hex()}")
            logging.info(f'Payload (binary): {"".join(format(byte, "08b") for byte in payload)}\n')
            return Message(code=Code.CHANGED)
        except Exception as e:
            logging.error(f"Error processing the request: {e}")
            return Message(code=Code.INTERNAL_SERVER_ERROR)


async def main():
    root = resource.Site()
    root.add_resource(("input",), MyResource())

    await Context.create_server_context(root)
    logging.info("CoAP server listening")
    await asyncio.sleep(3600)


if __name__ == "__main__":
    asyncio.run(main())
