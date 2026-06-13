import subprocess
import sys

TESTES = [
    ("10",  "8.0"),
    ("25", "20.0"),
    ("100", "80.0"),
    ("50",  "40.0"),
    ("1",   "0.8"),
]

print("=" * 40)
print("  Testador — O Café de Dona Terezinha")
print("=" * 40)

aprovados = 0

for entrada, esperado in TESTES:
    resultado = subprocess.run(
        [sys.executable, "terezinha.py"],
        input=entrada,
        capture_output=True,
        text=True
    )
    saida = resultado.stdout.strip()

    if saida == esperado:
        print(f"✅ Entrada: {entrada:>5}  →  Saída: {saida}  (correto!)")
        aprovados += 1
    else:
        print(f"❌ Entrada: {entrada:>5}  →  Saída: {saida}  (esperado: {esperado})")

print("-" * 40)
print(f"Resultado: {aprovados}/{len(TESTES)} testes passaram")

if aprovados == len(TESTES):
    print("🎉 Parabéns! Todos os testes passaram!")
else:
    print("😅 Quase lá! Revise o código e tente de novo.")

print("=" * 40)
