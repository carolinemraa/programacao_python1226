#aplicar cálculos percentuais em uma situação comercial.

#Situação-problema: uma empresa paga ao vendedor um salário-base acrescido de comissão sobre o total de vendas.

# solicitar vendedor, salário-base, valor das vendas e percentual de comissão; calcular a comissão e a remuneração total.

#Requisitos técnicos: float(), porcentagem, adição e formatação.

# Passo a passo: identifique a base de cálculo da comissão e determine o valor final.

# Dados de teste: Pedro, salário de R$ 1800, vendas de R$ 10000 e comissão de 5%
# Receba os valores financeiros.
# Calcule a remuneração.

vendedor = input("Vendedor: ")
salario_base = float(input("Salário-base: ").replace(",", "."))
vendas = float(input("Total de vendas: ").replace(",", "."))
comissao = float(input("Comissão (%): ").replace(",", "."))

valor_comissao = vendas * comissao / 100
total = salario_base + valor_comissao

print("=" * 40)
print("REMUNERAÇÃO DO VENDEDOR")
print("=" * 40)

print(f"Vendedor: {vendedor}")
print(f"Salário-base: R$ {salario_base:.2f}")
print(f"Total de vendas: R$ {vendas:.2f}")
print(f"Comissão ({comissao:.1f}%): R$ {valor_comissao:.2f}")
print(f"Remuneração total: R$ {total:.2f}")