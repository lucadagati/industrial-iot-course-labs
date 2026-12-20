"""CoAP example 2: GET server exposing /hello resource."""

import asyncio
from aiocoap import resource, Context, Message, Code
from coap_utils import print_coap_header


class HelloWorldResource(resource.Resource):
    async def render_get(self, request):
        print_coap_header(request)
        return Message(code=Code.CONTENT, payload=b"Hello, CoAP!")


async def main():
    root = resource.Site()
    root.add_resource(("hello",), HelloWorldResource())

    await Context.create_server_context(root, bind=("127.0.0.1", 5683))
    print("CoAP server started on 127.0.0.1:5683")
    await asyncio.sleep(3600)


if __name__ == "__main__":
    asyncio.run(main())
