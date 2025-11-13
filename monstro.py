import random
tipos_monstros = ["goblin", "esqueleto", "lobo gigante", "slime"]
locais_encontro = ["caverna escura", "floresta assombrada", "ruinas"]

tipo = random.choice(tipos_monstros)
local = random.choice(locais_encontro)

ficha_final = {
    "Tipo": tipo,
    "Local": local,
    "vida": random.randint(10, 50),
    "ataque": random.randint(1, 8)
}

print(f"Tipo de monstro: {ficha_final['Tipo']}")
print(f"Local de encontro: {ficha_final['Local']}")
print(f"vida do monstro: {ficha_final['vida']}")
print(f"Poder de Ataque: {ficha_final['ataque']}")
