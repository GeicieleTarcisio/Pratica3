"""1- Área da circunferência


A fórmula para calcular a área de uma circunferência é: área = π ×raio2. Considerando para
este problema que π = 3.14159265: 

• Efetue o cálculo da área, elevando o valor de raio ao quadrado e multiplicando por π. 

Entrada: A entrada contém um valor de ponto flutuante (dupla precisão), no caso, a variável
raio.
Saída: Apresente a mensagem "A=" seguido pelo valor da variável area, conforme exemplo
abaixo, com 4 casas após o ponto decimal.
"""
# Definindo o valor de pi
pi = 3.14159265

# Solicitando o valor do raio ao usuário
# O valor inserido é convertido para ponto flutuante (float)
raio = float(input("Digite o valor do raio: "))

# Calculando a área da circunferência
# A fórmula é A = pi * raio^2
area = pi * (raio ** 2)

# Exibindo o resultado formatado com 4 casas decimais
# A mensagem de saída deve ser "A=" seguida pelo valor da área
print(f"A={area:.4f}")