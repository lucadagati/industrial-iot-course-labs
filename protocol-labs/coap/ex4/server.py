"""CoAP ex4: multi-resource server with observe stream."""

import asyncio
import random
from aiocoap import resource, Context, Message, Code


class StatusResource(resource.Resource):
    async def render_get(self, request):
        return Message(code=Code.CONTENT, payload=b'{"line":"line1","status":"running"}')


class TemperatureResource(resource.ObservableResource):
    def __init__(self):
        super().__init__()
        self.temperature = 25.0

    async def update_loop(self):
        while True:
            self.temperature += random.uniform(-0.3, 0.5)
            self.updated_state()
            await asyncio.sleep(2)

    async def render_get(self, request):
        payload = f'{{"temperature_c":{self.temperature:.2f}}}'.encode()
        return Message(code=Code.CONTENT, payload=payload)


async def main():
    site = resource.Site()
    temp = TemperatureResource()
    site.add_resource(("line", "status"), StatusResource())
    site.add_resource(("line", "temperature"), temp)

    await Context.create_server_context(site, bind=("127.0.0.1", 5683))
    asyncio.create_task(temp.update_loop())
    print("CoAP ex4 server running on coap://127.0.0.1:5683")
    await asyncio.sleep(3600)


if __name__ == "__main__":
    asyncio.run(main())
