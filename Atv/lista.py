#Calcular consumo médio de um automóvel.

distancia = float(input("Qual a distância percorrida (km):"))
consumo = float(input("Qual o consumo de combustível gasto :"))

media = distancia / consumo

print(f"O consumo médio gasto foi de {media}")



# comissão do vendedor

vendedor = input("Digite seu nome: ")
salario = float(input("Digite seu salario (00.0): "))
vendas = float(input("Digite o total de vendas (em dinheiro 00.0): "))

comissao = vendas * 0.15

total = comissao + salario

print(f"{vendedor} com o salário fixo de R$ {salario}, seu salário total é de: R$ {total}")

# conversão de reais para dolar

cotaçao = float(input("Digite a atual cotação do real para dolar (00.0):"))
dolar = float(input("Digite o valor em dolar que deseja converter (00.0): "))

conversao = cotaçao * dolar

print(f" O valor em reais é de: R${conversao}")

# Rendimento mês

deposito = float(input("Digite o valor que foi depositado:"))

rendimento = deposito * 0.007
total = deposito + rendimento

print(f" Seu saldo será de R${total}")