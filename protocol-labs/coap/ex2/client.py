"""CoAP example 2: GET client with header inspection."""

import asyncio
from aiocoap import Context, Message, Code
from coap_utils import print_coap_header


async def main():
    context = await Context.create_client_context()
    request = Message(code=Code.GET, uri="coap://127.0.0.1:5683/hello")
    response = await context.request(request).response

    print_coap_header(response)
    print("Response code:", response.code)
    print("Payload:", response.payload.decode("utf-8"))


if __name__ == "__main__":
    asyncio.run(main())
