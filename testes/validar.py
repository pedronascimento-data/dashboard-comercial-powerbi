"""Confere a base sintética e reconcilia os KPIs sem dependências externas."""
import csv
from decimal import Decimal
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "dados" / "comercial_mensal.csv"

with BASE.open(encoding="utf-8", newline="") as file:
    rows = list(csv.DictReader(file))

keys = {(row["competencia"], row["representante"]) for row in rows}
assert len(rows) == len(keys) == 12, "Grão mensal duplicado ou faltante"
assert len({r["competencia"] for r in rows}) == 3
assert len({r["representante"] for r in rows}) == 4

fields = ("meta", "bruto", "devolucoes", "pedidos")
for row in rows:
    assert all(int(row[field]) >= 0 for field in fields)
    assert int(row["devolucoes"]) <= int(row["bruto"])

totals = {field: sum(int(row[field]) for row in rows) for field in fields}
assert totals == {"meta":809000,"bruto":862500,"devolucoes":19500,"pedidos":843}
liquido = totals["bruto"] - totals["devolucoes"]
assert liquido == 843000
atingimento = Decimal(liquido) / Decimal(totals["meta"])
ticket = Decimal(liquido) / Decimal(totals["pedidos"])
print("OK: 12 registros únicos; totais reconciliados.")
print(f"Meta: {totals['meta']}")
print(f"Faturamento líquido: {liquido}")
print(f"Atingimento: {atingimento:.2%}")
print(f"Ticket médio: {ticket:.2f}")
