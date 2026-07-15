# ==========================================
# EXERCÍCIO 1: Média de dois números
# ==========================================
print("--- Exercício 1: Média ---")
n1 = float(input("Insira o primeiro número: "))
n2 = float(input("Insira o segundo número: "))
print(f"A média do número {n1} e {n2} é {(n1+n2)/2}\n")


# ==========================================
# EXERCÍCIO 2: Cálculo da Idade Exata
# ==========================================
print("--- Exercício 2: Cálculo de Idade ---")
ano_nascimento = int(input("Qual seu ano de nascimento? "))
mes_nascimento = int(input("Digite o número do mês de nascimento: "))
dia_nascimento = int(input("Digite o dia de nascimento: "))

ano_atual = int(input("Insira o ano atual: "))
mes_atual = int(input("Digite o número do mês atual: "))
dia_atual = int(input("Digite o dia atual: "))

idade = ano_atual - ano_nascimento

# Se a pessoa não fez aniversário ainda neste ano, subtrai 1 da idade
if (mes_atual < mes_nascimento) or (mes_atual == mes_nascimento and dia_atual < dia_nascimento):
    idade -= 1

print(f"A idade exata da pessoa é: {idade} anos.\n")


# ==========================================
# EXERCÍCIO 3: Conversão de Temperatura
# ==========================================
print("--- Exercício 3: Conversão de Temperatura ---")
tempC = float(input("Insira a temperatura em Celsius: "))

fahr = (tempC * 1.8) + 32

print(f"{tempC}°C equivale a {fahr:.1f}°F.\n")


# ==========================================
# EXERCÍCIO 4: Área do Retângulo
# ==========================================
print("--- Exercício 4: Área do Retângulo ---")
base = float(input("Insira a base do retângulo: "))
altura = float(input("Insira a altura do retângulo: "))

area = base * altura
print(f"A área do retângulo é: {area}\n")


# ==========================================
# EXERCÍCIO 5: Perímetro do Quadrado
# ==========================================
print("--- Exercício 5: Perímetro do Quadrado ---")
lado = float(input("Insira o valor do lado do quadrado: "))

perimetro = lado * 4
print(f"O perímetro do quadrado é: {perimetro}\n")
