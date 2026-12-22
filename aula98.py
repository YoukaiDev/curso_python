import aula98_m
import aula98_m
import aula98_m
import importlib

print(aula98_m.variavel)

aula98_m.variavel = 'Hello World'

print(aula98_m.variavel)

importlib.reload(aula98_m)

print(aula98_m.variavel)
