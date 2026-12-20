"""WAMP ex4: combined Pub/Sub heartbeat and RPC control."""

import asyncio
from autobahn.asyncio.wamp import ApplicationSession, ApplicationRunner


class FactoryServer(ApplicationSession):
    async def onJoin(self, details):
        await self.register(self.set_target_speed, "factory.line1.set_target_speed")
        await self.register(self.get_health, "factory.line1.get_health")
        print("WAMP ex4 server ready")

        while True:
            self.publish("factory.line1.heartbeat", {"status": "ok", "target_speed": 120})
            await asyncio.sleep(1)

    def set_target_speed(self, speed):
        return {"accepted": True, "target_speed": speed}

    def get_health(self):
        return {"status": "ok", "temperature_c": 31.2}


if __name__ == "__main__":
    runner = ApplicationRunner(url="ws://localhost:8880/ws", realm="realm1")
    runner.run(FactoryServer)
