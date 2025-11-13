import random
racas = ["elfo", "humano", "anão", "meio-orc", "gnomo"]
classes = ["guerreiro(a)", "mago(a)", "ladino(a)", "clérigo", "barbáro"]

nomes_inicio = ["Zil", "Gro", "Bel", "Tor", "Fim"]
nomes_fim = ["Garn", "Dorn", "Fast", "Wick", "Bull"]

print("---BEM-VINDO À FORJA DE HERÓIS---")
print("Estamos criando um aventureiro...")

raca_heroi = random.choice(racas)
classe_heroi = random.choice(classes)
nome_heroi = f"{random.choice(nomes_inicio)} {random.choice(nomes_fim)}"

loot = ["poção de cura", "adaga enferrujada", "escudo de madeira", "maçã",
        "mapa antigo"]
mochila_heroi = []
for i in range(3):
    mochila_heroi.append(random.choice(loot))

ficha_final = {
    "Nome": nome_heroi,
    "raça": raca_heroi,
    "classe": classe_heroi,
    "força": random.randint(3, 18),
    "inteligência": random.randint(3, 18),
    "destreza": random.randint(3, 18),
    "carisma": random.randint(3, 18),
    "Inventário": mochila_heroi
}

print("\n--- FICHA PRONTA! ---")
print(f"Nome: {ficha_final['Nome']}")
print(f"Raça: {ficha_final['raça']}")
print(f"Classe: {ficha_final['classe']}")
print("--- status ---")
print(f"força: {ficha_final['força']}")
print(f"inteligência: {ficha_final['inteligência']}")
print(f"destreza: {ficha_final['destreza']}")
print(f"carisma: {ficha_final['carisma']}")
print(f"Seu inventário: {ficha_final['Inventário']}")
