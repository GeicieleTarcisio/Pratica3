"""
6- Calculadora de Comissão


Faça um programa que leia o nome de um vendedor, o seu salário fixo e o total de vendas
efetuadas por ele no mês (em dinheiro). Sabendo que este vendedor ganha 15% de comissão
sobre suas vendas efetuadas, informar o total a receber no final do mês, com duas casas decimais. 

Entrada: O arquivo de entrada contém um texto (primeiro nome do vendedor) e 2 valores de
dupla precisão (double) com duas casas decimais, representando o salário fixo do vendedor e
montante total das vendas efetuadas por este vendedor, respectivamente. 

Saída: Imprima o total que o funcionário deverá receber, conforme exemplo fornecido.
"""
# Objetivo: ler nome, salário fixo e total de vendas; comissão de 15% sobre as vendas;
# imprimir total a receber com 2 casas decimais no padrão "TOTAL = R$ X.YZ"

# --- entrada ---
nome = input("Nome do vendedor: ").strip()
salario_fixo = float(input("Salário fixo (R$): "))
total_vendas = float(input("Total de vendas no mês (R$): "))

# --- processamento ---
comissao = total_vendas * 0.15
Total = salario_fixo + comissao

# --- saída ---
print(f"Vendedor: {nome}")
print(f"TOTAL = R$ {Total:.2f}")