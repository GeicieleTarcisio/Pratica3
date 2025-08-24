"""
5) Verificador de Ano Bissexto

# 05_ano_bissexto.py
# Objetivo: dizer se um ano é bissexto
# Regra: divisível por 4 e (não divisível por 100, exceto se divisível por 400)

ano = int(input("Informe um ano (ex.: 2024): "))

# --- processamento ---
if (ano % 4 == 0) and (ano % 100 != 0 or ano % 400 == 0):
    print("Bissexto")
else:
    print("Não bissexto")
    """
# Objetivo: dizer se um ano é bissexto
# Regra: divisível por 4 e (não divisível por 100, exceto se divisível por 400)

ano = int(input("Informe um ano (ex.: 2024): "))

# --- processamento ---
if (ano % 4 == 0) and (ano % 100 != 0 or ano % 400 == 0):
    print("Bissexto")
else:
    print("Não bissexto")