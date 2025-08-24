"""
4- Conversor de Temperatura 

Crie um programa que converta temperaturas entre Celsius, Fahrenheit e Kelvin. 
O usuário deve informar a temperatura, a unidade de origem e a unidade para qual 
deseja converter.
"""
# --- funções auxiliares ---

def c_para_f(c):
    return (c * 9/5) + 32

def f_para_c(f):
    return (f - 32) * 5/9

def c_para_k(c):
    return c + 273.15

def k_para_c(k):
    return k - 273.15

# Conversões indiretas usando Celsius como "ponte"
def f_para_k(f):
    return c_para_k(f_para_c(f))

def k_para_f(k):
    return c_para_f(k_para_c(k))

# --- entrada ---
valor = float(input("Informe a temperatura: "))
origem = input("Unidade de ORIGEM (C/F/K): ").strip().upper()
destino = input("Unidade de DESTINO (C/F/K): ").strip().upper()

# --- validações ---
validas = {"C", "F", "K"}
if origem not in validas or destino not in validas:
    print("Unidade inválida. Use C, F ou K.")
else:
    # Regras físicas básicas: Kelvin não pode ser negativo
    if origem == "K" and valor < 0:
        print("Valor inválido: Kelvin não pode ser negativo.")
    else:
        # --- processamento ---
        if origem == destino:
            convertido = valor # nada a fazer
        else:
            if origem == "C" and destino == "F":
                convertido = c_para_f(valor)
            elif origem == "F" and destino == "C":
                convertido = f_para_c(valor)
            elif origem == "C" and destino == "K":
                convertido = c_para_k(valor)
            elif origem == "K" and destino == "C":
                convertido = k_para_c(valor)
            elif origem == "F" and destino == "K":
                convertido = f_para_k(valor)
            elif origem == "K" and destino == "F":
                convertido = k_para_f(valor)

        # --- saída ---
        # Mostra com 2 casas, mas ajuste se quiser mais precisão
        print(f"Resultado: {valor:.2f}{origem} = {convertido:.2f}{destino}")