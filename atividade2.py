#entrada idade do usuario, ano atual. após isso, deve apresentar o ano de nascimento do usuario.

anoAtual = 2026
#INPUT
idade = int(input("Insira sua idade: "))

#PROCESS
nascimento = (anoAtual - 1) -   idade

#OUTPUT
print(f"Seu ano de nascimento é {nascimento}")