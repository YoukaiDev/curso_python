import importlib.util
import sys
import math

# OBS.: Você deve executar o arquivo.py a partir do diretório dele; caso contrário, você terá de mudar o caminho do arquivo do módulo a ser importado

# Caminho do módulo a ser importado
path = './module.py' # caminho relativo, pois está no mesmo diretório que o arquivo atual (main.py)

# Obtendo o objeto ModuleSpec, que contém as informações sobre o módulo e de como carregá-lo
spec = importlib.util.spec_from_file_location("nome_diferente_do_nome_do_arquivo", path) # este método pede o nome que você quer dar ao módulo e o caminho do módulo

print(spec)

# Carregando o módulo a partir do spec
module = importlib.util.module_from_spec(spec) # obtendo o objeto módulo

print('nome_diferente_do_nome_do_arquivo' in sys.modules) # apesar de termos obtido o objeto módulo, ele não fica em cache

# Executando o módulo
loader = spec.loader # obtendo o loader responsável por carregar o módulo alvo (cada módulo tem um tipo de finder e de loader específico)

loader.exec_module(module)

print('nome_diferente_do_nome_do_arquivo' in sys.modules) # não fica em cache, nem mesmo quando executamos o módulo

sys.modules['nome_diferente_do_nome_do_arquivo'] = module # devemos colocar em cache explicitamente

print('nome_diferente_do_nome_do_arquivo' in sys.modules) # agora, sim


print(module)

print()

module.greet()



print('\n\n\n\n')

for module in sys.modules:
    print(module)