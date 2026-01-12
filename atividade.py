import random, time, sys

cardapio = {
    "normal": [
        "Feijoada",
        "Arroz, feijão e bife",
        "Lasanha à bolonhesa",
        "Frango assado com batatas",
        "Carne de panela com arroz"
    ],
    "normal_dieta": [
        "Frango grelhado",
        "Carne magra grelhada",
        "Peixe assado com legumes",
        "Arroz integral com frango desfiado",
        "Omelete de claras com legumes"
    ],
    "vegetariano": [
        "Macarrão ao molho de tomate",
        "Lasanha de legumes",
        "Risoto de cogumelos",
        "Panqueca de espinafre",
        "Hambúrguer vegetariano"
    ],
    "vegetariano_dieta": [
        "Salada verde com grão-de-bico",
        "Legumes cozidos no vapor",
        "Quinoa com legumes",
        "Sopa de legumes",
        "Salada de folhas com tofu grelhado"
    ],
}

cliente = input("Olá, qual o seu nome? ")
print()

print(f"Nome do cliente: {cliente}")

pergunta1 = input("Cliente vegetariano? (sim/nao): ")
pergunta2 = input("Cliente de dieta? (sim/nao): ")
print("-----------------------------------\n")

if pergunta1 == "sim" and pergunta2 == "sim":
    print(f"Cliente: {cliente}")
    print("Sugestão de prato: ", random.choice(cardapio["vegetariano_dieta"]))
    print("\n-----------------------------------")

elif pergunta1 == "sim" and pergunta2 == "nao":
    print(f"Cliente: {cliente}")
    print("Sugestão de prato: ", random.choice(cardapio["vegetariano"]))
    print("\n-----------------------------------")
    
elif pergunta1 == "nao" and pergunta2 == "sim":
    print(f"Cliente: {cliente}")
    print("Sugestão de prato: ", random.choice(cardapio["normal_dieta"]))
    print("\n-----------------------------------")
    
elif pergunta1 == "nao" and pergunta2 == "nao":
    print(f"Cliente: {cliente}")
    print("Sugestão de prato: ", random.choice(cardapio["normal"]))
    print("\n-----------------------------------")
    
else:
    print("Resposta inválida\nAceitamos apenas 'sim' ou 'nao' como resposta.\n")
    sys.exit()
    
pagamento = input("Qual a forma de pagamento: (dinheiro/cartao): ")

if pagamento == "dinheiro":
    print("\n **Cliente possui 15% de desconto**\n")
    print ("Programa finalizado. Tempo de execução: ", time.process_time(), "segundos")
        
elif pagamento == "cartao":
    print("\n **Cliente não possui desconto**\n")
    print ("Programa finalizado. Tempo de execução: ", time.process_time(), "segundos")
    
else:
    print("Resposta inválida\nAceitamos apenas 'dinheiro' ou 'cartao' como resposta.\n")
    sys.exit()