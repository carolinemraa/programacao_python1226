largura = float(input("Largura em metros: "))
comprimento = float(input("Comprimento em metros: "))
preco_m2 = float(input("Preço por metro quadrado: "))

area = largura * comprimento
perimetro = 2 * (largura + comprimento)
valor_total = area * preco_m2

print("=" * 40)
print("AVALIAÇÃO DE TERRENO")
print("=" * 40)

print(f"Largura: {largura:.2f} m")
print(f"Comprimento: {comprimento:.2f} m")
print(f"Área: {area:.2f} m²")
print(f"Perímetro: {perimetro:.2f} m")
print(f"Preço por m²: R$ {preco_m2:.2f}")
print(f"Valor total: R$ {valor_total:.2f}")