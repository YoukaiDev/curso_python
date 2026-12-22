import modulo
import sys

for i in modulo.__dict__['math'].__dict__:
    print(i)

print()

gerar = modulo.gerador()

print(gerar())
print(gerar())
print(gerar())
print(gerar())
print(gerar())
print(gerar())
print(gerar())

print('\n\n')

print(sys.modules) # cache global de módulos carregados para este arquivo (principal.py)

print('\n\n')

print(sys.modules['modulo'])

print('\n\n')

print(sys.meta_path)


print('\n\n')

print(sys.path)


print('\n\n\n\n')

import importlib.util
import importlib

spec = importlib.util.find_spec('math')

print(spec)

importlib.reload(modulo)