import subprocess

# Quantidade de testes
NUM_TESTES = 45
START_POINT = 1

# Lendo o gabarito
gabarito = {}

with open("testes/gabarito.txt", "r") as arquivo:
    for linha in arquivo:
        numero, resultado = linha.strip().split(":")
        gabarito[int(numero)] = resultado.strip().lower()

# Contadores
acertos = 0
erros = 0

# Executando os testes
for i in range(START_POINT, NUM_TESTES + 1):

    comando = [
        "python",
        "s5_solver.py",
        "-t",
        "-f",
        f"testes/testes{i}.txt"
    ]

    processo = subprocess.run(
        comando,
        capture_output=True,
        text=True
    )

    resultado = processo.stdout.strip().lower()
    esperado = gabarito[i]

    if resultado == esperado:
        print(f"Teste {i}: OK ({resultado})")
        acertos += 1
    else:
        print(f"Teste {i}: ERRO")
        print(f"  Esperado: {esperado}")
        print(f"  Obtido:   {resultado}")
        erros += 1

# Resultado final
print("\n========== RESUMO ==========")
print(f"Testes executados: {NUM_TESTES}")
print(f"Acertos: {acertos}")
print(f"Erros: {erros}")
print("============================")