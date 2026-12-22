media = 8
frequencia = 75
# monte o algoritmo para retornar true ou false
# se aluno aprovado com média acima de 7 e frequência acima ou igual a 75
# use input para informar a média e a frequência

media = float(input("Digite a média do aluno: "))
frequencia = float(input("digite a frequência do aluno(%): "))

teste = media > 7 and frequencia >= 80
print(f"Média do aluno: {media}")
print(f"Frequência do aluno: {frequencia}")
print(f"A média e a frequência aprovam o aluno? {teste}")