print("--- Verificador de Datas 2026 ---")
mes = int(input("Digite o mês (2, 3 ou 4): "))
dia = int(input("Digite o dia: "))

match mes:
    case 2: # Fevereiro 2026
        match dia:
            case 1 | 8 | 15 |  22 | 29:
                print(f"O dia {dia} de fevereiro é domingo")
            case 7 | 14 | 21 | 28:
                print(f"O dia {dia} de fevereiro é sábado")
            case 16:
                print(f"O dia {dia} de fevereiro é Carnaval (ponto facultativo)")
            case 17:
                print(f"O dia {dia} de fevereiro é Feriado de Carnaval")
            case 18:
                print(f"O dia {dia} de fevereiro é Quarta-feira de Cinzas")
            case _:
                if 1 <= dia <= 28:
                    print(f"O dia {dia} de fevereiro é um dia da semana")
                else:
                    print("Dia inválido para fevereiro")

    case 3: # Março 2026
        match dia:
            case 1 | 8 | 15 | 22 | 29:
                print(f"O dia {dia} de março é domingo")
            case 7 | 14 | 21 | 28:
                print(f"O dia {dia} de março é sábado")
            case _:
                if 1 <= dia <= 31:
                    print(f"O dia {dia} de março é um dia da semana")
                else:
                    print("Dia inválido para março")

    case 4: # Abril 2026
        match dia:
            case 5 | 12 | 19 | 26:
                print(f"O dia {dia} de abril é domingo")
            case 4 | 11 | 18 | 25:
                print(f"O dia {dia} de abril é sábado")
            case 3:
                print(f"O dia {dia} de abril é Sexta-feira Santa (Feriado)")
            case 21:
                print(f"O dia {dia} de abril é Tiradentes (Feriado)")
            case _:
                if 1 <= dia <= 30:
                    print(f"O dia {dia} de abril é um dia da semana")
                else:
                    print("Dia inválido para abril")
    
    case _:
        print("Mês não suportado pelo programa (apenas 2, 3 e 4)")
        
        
        

    