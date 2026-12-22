velocidade = 61
local_carro = 101

RADAR_1 = 60
LOCAL_1 = 100
RADAR_RANGE = 1

esta_na_area_do_radar_1 = (local_carro >= LOCAL_1 - RADAR_RANGE) and (local_carro <= LOCAL_1 + RADAR_RANGE)
esta_acima_da_velocidade = velocidade > 60

if esta_na_area_do_radar_1 and esta_acima_da_velocidade:
    print('Acima do limite permitido. Você foi multado no Radar 1!')
else:
    print('Você está dentro do limite permitido!')