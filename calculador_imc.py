"""
3- Calculadora de IMC

Desenvolva um programa que calcule o Índice de Massa Corporal (IMC) de uma pessoa.
O programa deve solicitar o peso (em kg) e a altura (em metros) do usuário,
calcular o IMC e fornecer a classificação de acordo com a tabela padrão de IMC.


< 18.5: classificacao = "Abaixo do peso" 

< 25: classificacao = "Peso normal"

 < 30: classificacao = "Sobrepeso"

 Para os demais cenários: classificacao = "Obeso"
 """
# entrada
peso = float(input("Informe seu peso (kg): "))
altura = float(input("Informe sua altura (m), ex.: 1.70: "))

# Validação para evitar divisão por zero ou valores impossíveis
if altura <= 0:
    print("Altura inválida.")
else:
    # --- processamento ---
    imc = peso / (altura ** 2)

    # Classificação: menor que 18.5, menor que 25, menor que 30, senão obeso
    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif imc < 25:
        classificacao = "Peso normal"
    elif imc < 30:
        classificacao = "Sobrepeso"
    else:
        classificacao = "Obeso"

    # saída 
    print(f"IMC: {imc:.2f}")
    print(f"Classificação: {classificacao}")