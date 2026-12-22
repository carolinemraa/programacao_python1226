produto = input("Produto: ")
preco = float(input("Preço unitário: ").replace(",", "."))
quantidade = int(input("Quantidade: "))
taxa = float(input("Percentual de desconto: "))

subtotal = preco * quantidade
desconto = subtotal * taxa / 100
total = subtotal - desconto

print("=" * 40)
print("RESUMO DA VENDA")
print("=" * 40)

print(f"Produto: {produto}")
print(f"Preço unitário: R$ {preco:.2f}")
print(f"Quantidade: {quantidade}")
print(f"Subtotal: R$ {subtotal:.2f}")
print(f"Desconto: {taxa:.1f}%")
print(f"Valor do desconto: R$ {desconto:.2f}")
print(f"Total a pagar: R$ {total:.2f}")