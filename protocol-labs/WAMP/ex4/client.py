"""WAMP ex4: subscribes heartbeat and invokes RPC endpoints."""

from autobahn.asyncio.wamp import ApplicationSession, ApplicationRunner


class FactoryClient(ApplicationSession):
    async def onJoin(self, details):
        await self.subscribe(self.on_heartbeat, "factory.line1.heartbeat")
        print("Subscribed to heartbeat")

        health = await self.call("factory.line1.get_health")
        print("Health:", health)

        result = await self.call("factory.line1.set_target_speed", 130)
        print("Control result:", result)

    async def on_heartbeat(self, payload):
        print("Heartbeat:", payload)


if __name__ == "__main__":
    runner = ApplicationRunner(url="ws://localhost:8880/ws", realm="realm1")
    runner.run(FactoryClient)
