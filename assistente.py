print("🤖 Programador IA iniciado")
print("Digite 'sair' para fechar")

while True:
    pergunta = input("\nVocê: ")

    if pergunta.lower() == "sair":
        print("Assistente encerrado.")
        break

    print("\n🤖 IA: Entendi sua ideia:")
    print(pergunta)
    print("Vou ajudar a transformar isso em código.")
