#Situação-problema: calcular a idade de uma pessoa após determinada quantidade de anos.
#solicitar nome, idade atual e quantidade de anos para projeção; apresentar a idade futura.
#Requisitos técnicos: input(), int(), adição e f-strings.

nome = input("Cliente: ")
idade = int(input("Idade atual: "))
projecao = int(input("Período da projeção: "))

idadefut = idade + projecao

print(f"Cliente: {nome}")
print(f"Idade atual: {idade}")
print(f"Período da projeção: {projecao}")
print(f"Idade futura: {idadefut}")