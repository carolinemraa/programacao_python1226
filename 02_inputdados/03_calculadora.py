numero1 = int(input("Primeiro número inteiro: "))
numero2 = int(input("Segundo número inteiro diferente de zero: "))

soma = numero1 + numero2
subtração = numero1 - numero2
multiplicação = numero1 * numero2

divisão = numero1 / numero2
quociente = numero1 % numero2
resto = numero1 % numero2
potência = numero1 ** numero2

print("=" * 40)
print("CALCULADORA ARITMÉTICA")
print("=" * 40)

print(f"Soma: {soma}")
print(f"Subtração: {subtração}")
print(f"Multiplicação: {multiplicação}")
print(f"Divisão: {divisão:.2f}")
print(f"Divisão pelo piso: {quociente}")
print(f"Resto: {resto}")
print(f"Potência: {potência}")

