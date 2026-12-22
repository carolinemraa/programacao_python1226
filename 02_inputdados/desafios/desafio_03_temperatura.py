# Situação-problema: converter temperaturas de Celsius para Fahrenheit.
# receber uma temperatura em Celsius e apresentar seu equivalente em Fahrenheit.
# Requisitos técnicos: float(), multiplicação, divisão, adição e f-strings.

# ~Conversão de temperatura~
# Para converter uma temperatura em Celsius para Fahrenheit, multiplicamos o valor por 9/5 e adicionamos 32.

celsius = float(input("Temperatura em Celsius: "))

print("=" * 40)
print("Conversor de temperatura")
print("=" * 40)

fahrenheit = celsius * 9 / 5 + 32

print(f"{fahrenheit:.2f}")