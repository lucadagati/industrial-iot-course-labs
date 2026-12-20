"""CoAP example 1: interactive POST client."""

import asyncio
from aiocoap import Context, Message
from aiocoap.numbers.codes import Code


async def main():
    context = await Context.create_client_context()

    while True:
        user_input = input("Insert a message to send to the server: ")

        if user_input.isdigit():
            number = int(user_input)
            payload = number.to_bytes(length=1, byteorder="big")
        else:
            payload = user_input.encode("utf-8")

        request = Message(code=Code.POST, payload=payload)
        request.set_request_uri("coap://localhost/input")
        await context.request(request).response


if __name__ == "__main__":
    asyncio.run(main())
