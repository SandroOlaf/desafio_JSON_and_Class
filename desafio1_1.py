import json

from desafio_1 import CAMINHO_ARQUIVO, Carro, fazer_dump

fazer_dump()

with open(CAMINHO_ARQUIVO, 'r') as arquivo:
    carros = json.load(arquivo)
    carros1 = Carro(**carros[0])
    carros2 = Carro(**carros[1])
    carros3 = Carro(**carros[2])

    print(carros1.marca, carros1.ano, carros1.gasolina)
    print(carros2.marca, carros2.ano, carros2.gasolina)
    print(carros3.marca, carros3.ano, carros3.gasolina)