import Pyro5.api

calc = Pyro5.api.Proxy("PYRO:calculator@localhost:41309")
print(calc.add(3, 4))  # 7