import Pyro5.api

@Pyro5.api.expose
class Calculator:
    def add(self, a, b):
        return a + b

daemon = Pyro5.api.Daemon()
uri = daemon.register(Calculator, objectId="calculator")
print(f"URI: {uri}")
daemon.requestLoop()