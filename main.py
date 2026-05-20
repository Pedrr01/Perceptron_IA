# Dados de treinamento
dados = [
    ([0, 0], 0),  # João
    ([0, 1], 0),  # Hugo
    ([1, 0], 1),  # Zé
    ([1, 1], 1)   # Luiz
]

w = [0.0, 0.0]

alpha = 0.1

ciclos = 2

print("Pesos iniciais:", w)
print("-" * 40)

for epoca in range(ciclos):
    print(f"\n----- CICLO {epoca + 1} -----")

    for x, d in dados:

        u = x[0] * w[0] + x[1] * w[1]

        y = 1 if u >= 0 else 0

        erro = d - y

        w[0] = w[0] + alpha * erro * x[0]
        w[1] = w[1] + alpha * erro * x[1]

        print(f"\nEntrada: {x}")
        print(f"Saída desejada: {d}")
        print(f"Saída obtida: {y}")
        print(f"Erro: {erro}")
        print(f"Novos pesos: {w}")

print("\n----- RESULTADO FINAL -----")
print("Pesos finais:", w)