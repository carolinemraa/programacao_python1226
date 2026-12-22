# calcular valores individuais e o total de uma compra.
# Situação-problema: calcular uma venda contendo dois produtos diferentes.

# Requisitos funcionais: solicitar nome, preço e quantidade de cada produto; calcular os subtotais e o total geral.
# Requisitos técnicos: input(), int(), float(), multiplicação, adição e formatação.

produto1 = input("Produto 1: ")
preco1 = float(input("Preço do primeiro produto: ".replace(",", ".")))
quantidade1 = int(input("Quantidade do primeiro produto: "))

produto2 = input("Produto 2: ")
preco2 = float(input("Preço do segundo produto: ".replace(",", ".")))
quantidade2 = int(input("Quantidade do segundo produto: "))

total1 = preco1 * quantidade1
total2 = preco2 * quantidade2

total = total1 + total2

print("=" * 40)
print("RESUMO DA COMPRA")
print("=" * 40)

print(f"{produto1}: R$ {total1:.2f}")
print(f"{produto2}: R$ {total2:.2f}")
print(f"Total geral: R$ {total:.2f}")