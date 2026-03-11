opcoes = ["pedra","papel","tesoura"]

derrotas = 0
vitoria_maquina = 0
vitoria_jogador = 0
vitoria_sequencia = 0

print(f"\n  Você tem 3 vidas. Aproveite bem!! ")


vitoria = {
        "pedra":   "tesoura",
        "tesoura": "papel",
        "papel":   "pedra"
        
    }


while derrotas < 3 and vitoria_sequencia < 3:
    vidas = 3 - derrotas
    print("=-=" * 15)
    print(f"Vidas restantes: {vidas} | Sequência de vitórias: {vitoria_sequencia}/3")
    print("=-=" * 15)
    jogador = input("Para jogar escolha entre pedra, papel ou tesoura:").lower()


    if jogador == "sair":
        print("Você desistiu. Volte mais forte!!")
        print(f" | Você: {vitoria_jogador} | Maquina: {vitoria_maquina}")
        break

    if jogador not in opcoes:
        print("Opção inválida!")
        continue

    escolha = hash(jogador + str(id(jogador)))
    numero = abs(escolha) % 3
    computador = opcoes[numero]

    print("=-=" * 15)
    print("a maquina escolheu:", computador)


    if vitoria[jogador] == computador:
        print("------ VOCÊ GANHOU!!! ------")
        vitoria_jogador += 1
        vitoria_sequencia += 1
        derrotas = 0
    elif jogador == computador:
        print("------ EMPATE!! ------")
        vitoria_sequencia = 0
        derrotas = 0    
    else:
         print("------ VOCÊ PERDEU!! ------")
         vitoria_maquina += 1
         vitoria_sequencia = 0
         derrotas += 1
if vitoria_sequencia == 3:
    print(" ------ UAU!! Você foi forte o bastante para me vencer !!! ------")
    print(f" | Você: {vitoria_jogador} | Maquina: {vitoria_maquina}")
elif derrotas == 3:
    print(f"\n------ Suas Vidas acabaram. VOCÊ PERDEU!!!! ------")
    print(f" | Você: {vitoria_jogador} | Maquina: {vitoria_maquina}")

        

        # Explicação: usando a função dicionário é possível implementar a lógica do jokenpô: pedra > tesoura, tesoura > papel, papel > pedra, e usando if se caso o jogador e máquina
        # escolher a mesma opção. Usando hash, str, id e abs é possível aleatorizar a escolha entre as três opções, 0,1 ou 2, e converter em string : pedra, papel ou tesoura,
        # com a certeza que o retorno sempre será positivo. O placar é atualizado a cada jogada e mostrado ao jogador. 
        # Caso o jogador perca três vezes consecutivas o jogo é encerrado automaticamente, e com três vitórias consecutivas o jogador vence o jogo, encerrando automaticamente.  