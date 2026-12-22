# Situação-problema: Apresentar uma ficha simplificada de funcionário.
# Solicitar nome, cargo, idade e salário e apresentar uma ficha organizada.
# Requisitos técnicos: input(), int(), float(), print() e f-strings.

nome = input("Nome: ")
cargo = input("Cargo: ")
idade = int(input("Idade: "))
salario = float(input("Salário: ").replace(",", "."))

print("=" * 40)
print("FICHA  DO FUNCIONÁRIO")
print("=" * 40)

print(f"Nome: {nome}")
print(f"Cargo: {cargo}")
print(f"Idade: {idade}")
print(f"Salário: R$ {salario:.2f}")
