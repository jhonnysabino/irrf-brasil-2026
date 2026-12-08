"""Calculo do IRRF mensal 2026 (Receita Federal + Lei 15.270/2025)."""
import csv, sys

def irrf_bruto(base):
    if base <= 2428.80: return 0.0
    if base <= 2826.65: return base*0.075 - 182.16
    if base <= 3751.05: return base*0.15 - 394.16
    if base <= 4664.68: return base*0.225 - 675.49
    return base*0.275 - 908.73

def redutor(rend):
    if rend <= 5000.00: return irrf_bruto(rend)  # zera
    if rend <= 7350.00: return 978.62 - 0.133145*rend
    return 0.0

def irrf(rend):
    return max(irrf_bruto(rend) - redutor(rend), 0.0)

if __name__ == "__main__":
    base = float(sys.argv[1]) if len(sys.argv) > 1 else 6000.0
    print(f"Base de calculo: R$ {base:,.2f}")
    print(f"IRRF bruto: R$ {irrf_bruto(base):,.2f}")
    print(f"Redutor: R$ {redutor(base):,.2f}")
    print(f"IRRF a pagar: R$ {irrf(base):,.2f}")