# Construir expressões matemáticas com múltiplas variáveis.
# Calcular a média de quatro avaliações de um aluno.

# Requisitos funcionais: solicitar o nome, as quatro notas e apresentar a média.
# Requisitos técnicos: float(), adição, divisão, parênteses e f-strings.

aluno = input("Nome do aluno: ")
nota1 = float(input("Primeira nota: ").replace(",", "."))
nota2 = float(input("Segunda nota: ").replace(",", "."))
nota3 = float(input("Terceira nota: ").replace(",", "."))
nota4 = float(input("Terceira nota: ").replace(",", "."))

media = (nota1 + nota2 + nota3) / 3

print("=" * 40)
print("BOLETIM ESCOLAR")
print("=" * 40)

print(f"Aluno: {aluno}")
print(f"Nota 1: {nota1:.2f}")
print(f"Nota 2: {nota2:.2f}")
print(f"Nota 3: {nota3:.2f}")
print(f"Nota 4: {nota3:.2f}")
print(f"Média: {media:.2f}")



# Solicite as quatro avaliações.
# Desenvolva o cálculo da média.