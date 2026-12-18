aluno = input("Nome do aluno: ")

nota1 = float(input("Primeira nota: "))
nota2 = float(input("Segunda nota: "))
nota3 = float(input("Terceira nota: "))

media = (nota1 + nota2 + nota3) / 3

print("= * 40")
print("BOLETIM ESCOLAR")
print("=" * 40)

print(f"Aluno: {aluno}")
print(f"Nota 1: {nota1}")
print(f"Nota 2: {nota2:.2f}")
print(f"Nota 3: {nota3:.2f}")
print(f"Média: {media:.2f}")

git add . 
git commit -m "atividades"
git push --set-upstream origin 02_inputdados
