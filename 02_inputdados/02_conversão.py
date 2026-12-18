produto = input("Produto: ").strip()
quantidade = int(input("Quantidade: "))
preço = float(input("Preço: ").replace(",","."))

print("=" *40)
print("CADASTRO DE PRODUTO")
print("=" * 40)

print(f"Produto: {produto}")
print(f"Quantidade: {quantidade}")
print(f"Preço: R$ {preço:.2f} ")

print("\nTIPOS DE DADOS")
print(type(produto))
print(type(quantidade))
print(type(preço))

