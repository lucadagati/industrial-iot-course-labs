"""WAMP example 2: RPC calculator server."""

from autobahn.asyncio.wamp import ApplicationSession, ApplicationRunner

class CalculatorComponent(ApplicationSession):

    async def onJoin(self, details):
        print("RPC server is ready")

        await self.register(self.add, "com.example.add")
        await self.register(self.subtract, "com.example.subtract")
        await self.register(self.multiply, "com.example.multiply")
        await self.register(self.divide, "com.example.divide")
        print("Registered add/subtract/multiply/divide procedures")

    def add(self, a, b):
        result = a + b
        print(f"Adding: {a} + {b} = {result}")
        return result

    def subtract(self, a, b):
        result = a - b
        print(f"Subtracting: {a} - {b} = {result}")
        return result

    def multiply(self, a, b):
        result = a * b
        print(f"Multiplying: {a} * {b} = {result}")
        return result

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Division by zero is not allowed")
        result = a / b
        print(f"Dividing: {a} / {b} = {result}")
        return result

if __name__ == "__main__":
    runner = ApplicationRunner(url="ws://localhost:8880/ws", realm="realm1")
    runner.run(CalculatorComponent)
