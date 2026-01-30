from Dados import Dados
from Formulas import Formulas 

print('------------------------- Programa Para Calculo Financeiro -----------------------------')
print()

# Criando objeto da classe importada
dados_user = Dados().coletar()
calc = Formulas(dados_user)

print("TESTE DE FÓRMULAS")
print(f"Capital: R$ {dados_user.capital}")
print(f"Taxa (i): {dados_user.taxa*100}%")
print(f"Tempo (n): {dados_user.tempo} meses")

print("\n JUROS COMPOSTOS: ")
print(f"Montante: R$ {calc.montante_composto():.2f}")
print(f"Juros: R$ {calc.juros_composto():.2f}")

print("\n JUROS SIMPLES: ")
print(f"Montante R$ {calc.montante_simples():.2f}")
print(f"Juros R$ {calc.juros_simples():.2f}")

print("\n DIFERENÇA:")
diff = calc.montante_composto() - calc.montante_simples()
print(f"Compostos são R$ {diff:.2f} maiores")
      


