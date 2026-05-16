# Exercício - Salve sua classe em JSON
# Salve os dados da sua classe em JSON
# e depois crie novamente as instâncias
# da classe com os dados salvos
# Faça em arquivos separados.
import json

CAMINHO_ARQUIVO = 'desafio1.json'

class Carro:
    def __init__(self, marca, ano, gasolina, partida=False):
        self.marca = marca
        self.ano = ano
        self.gasolina = gasolina
        self.partida = partida
    

    def combustivel(self):
        if self.gasolina == 0:
            print(f"O {self.marca} está parando agora, sem gasolina")
            return
        elif self.gasolina <= 60:
            print(f"Abastecer o {self.marca}")
            return
        else:
            print(f"Tanque Cheio do {self.marca}")
            return

    def informations_car(self):
        print(f"Informations in The Car : {self.marca} {self.ano} - Combustivel: {self.gasolina}")

    def ligar(self):
        if self.gasolina == 0:
            print("Carro sem gasolina, não é possivel ligar!!!!")
            return
        
        if self.partida:
            print(f"O {self.marca} já está ligado")
            return
        
        print(f"Ligando o {self.marca}")
        self.partida = True

    def desligar(self):
        if not self.partida:
            print("Carro já está desligado")
            return
        
        print(f'Desligando o {self.marca}')
        self.partida = False
        
    
carro1 = Carro("Yaris", 2026, 90)
carro2 = Carro("Corolla", 2023, 50)
carro3 = Carro("Mercedes Benz", 2021, 0)

dicionario = [carro1.__dict__, carro2.__dict__, carro3.__dict__]

def fazer_dump():
        with open(CAMINHO_ARQUIVO, 'w') as arquivo:
            print('Fazendo DUMP')
            json.dump(dicionario, arquivo, ensure_ascii=False, indent=2)

fazer_dump()


print()
carro1.informations_car()
print()
carro1.combustivel()
print()
carro1.ligar()
print()
carro1.ligar()
print()
carro1.desligar()
print()
carro1.desligar()
print()


print()
carro2.informations_car()
print()
carro2.combustivel()
print()
carro2.ligar()
print()
carro2.ligar()
print()
carro2.desligar()
print()
carro2.desligar()
print()


print()
carro3.informations_car()
print()
carro3.combustivel()
print()
carro3.ligar()
print()
carro3.ligar()
print()
carro3.desligar()
print()
carro3.desligar()
print()

