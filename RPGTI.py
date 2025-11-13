import random

racas = ["humano", "goblin", "Orc", "Gigante", "fenrir"]
classes = ["espadachim", "mago", "necromancer", "arqueiro"]

nome = ["cleiton", "chuu", "CARLOS ", "jobson ", "pedro "]
sobrenome = ["rasta", "xin-ling", "aquamarinus", "Nascimento"]

print("--BEM VINDO AO RPG T.I--")
print("SEU PERSONAGEM JA ESTA SENDO CRIADO")

raca_heroi = random.choice(racas)
classe_heroi = random.choice(classes)
nome_heroi = f"{random.choice(nome)}{random.choice(sobrenome)}"

itens_iniciais = ["poçao de cura", "Pao", "Maça", "Mapa do tesourro"]
mochila_heroi = []

for _ in range(3):
    item = random.choice(itens_iniciais)
    mochila_heroi.append(item)

ficha_final = {
    "Nome": nome_heroi,
    "Raça": raca_heroi,
    "Classe": classe_heroi,
    "Força": random.randint(3, 20),
    "Inteligencia": random.randint(3, 20),
    "Destreza": random.randint(3, 20),
    "Carisma": random.randint(3, 20),
    "Inventario": mochila_heroi
}

print("\n--FICHA PRONTA NASCA HEROI!!!--")
print(f"Nome:{ficha_final['Nome']}")
print(f"Raça:{ficha_final['Raça']}")
print(f"Classe:{ficha_final['Classe']}")
print("--ESTATUS APAREÇA A ESTE GRANDE HEROI")
print(f"Força:{ficha_final['Força']}")
print(f"Inteligencia:{ficha_final['Inteligencia']}")
print(f"Destreza:{ficha_final['Destreza']}")
print(f"Carisma:{ficha_final['Carisma']}")
print("--INVENTARIO--")
print(f"Inventario:{ficha_final['Inventario']}")
