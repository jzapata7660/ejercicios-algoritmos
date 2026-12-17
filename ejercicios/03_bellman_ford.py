"""Bellman-Ford: arbitraje de monedas

Transforma tasas de cambio ficticias a pesos logarítmicos y detecta un ciclo negativo alcanzable.
Datos hipotéticos para el curso de Análisis de Algoritmos.
"""

import argparse
from math import inf, log

MONEDAS = ["USD","PEN","EUR"]
TASAS = [("USD","PEN",3.70), ("PEN","EUR",0.25), ("EUR","USD",1.10),
         ("USD","EUR",0.90), ("EUR","PEN",3.95), ("PEN","USD",0.265)]

def bellman_ford_arbitraje(monedas,tasas,origen):
    """Una ronda adicional detecta ciclos negativos alcanzables."""
    aristas = [(u,v,-log(r)) for u,v,r in tasas]
    d = {v:inf for v in monedas}
    d[origen] = 0.0
    pred = {v:None for v in monedas}
    fases = [d.copy()]
    ultimo = None
    for _ in range(len(monedas)):  # V-1 pasadas + 1 de detección
        ultimo = None
        for u,v,w in aristas:
            if d[u] != inf and d[u]+w < d[v]-1e-12:
                d[v] = d[u]+w
                pred[v] = u
                ultimo = v
        fases.append(d.copy())
        if ultimo is None:
            return None, fases
    x = ultimo
    for _ in monedas:
        x = pred[x]
    ciclo = [x]
    y = pred[x]
    while y != x:
        ciclo.append(y)
        y = pred[y]
    ciclo.append(x)
    ciclo.reverse()
    # Rotar para mostrar USD al inicio si pertenece al ciclo
    if origen in ciclo[:-1]:
        i = ciclo[:-1].index(origen)
        nodos = ciclo[:-1]
        ciclo = nodos[i:] + nodos[:i] + [origen]
    return ciclo, fases

def demo_bellman():
    print("\nBELLMAN-FORD | Arbitraje simulado (sin costos)")
    ciclo,fases = bellman_ford_arbitraje(MONEDAS,TASAS,"USD")
    for i,d in enumerate(fases): print("Pasada",i,{k:round(v,6) for k,v in d.items()})
    print("Ciclo:", " -> ".join(ciclo or []))
    if ciclo:
        tasas = {(u,v):r for u,v,r in TASAS}
        monto = 100
        for u,v in zip(ciclo,ciclo[1:]):
            monto *= tasas[u,v]
            print(f"{u} -> {v}: {monto:.4f} {v}")
        print(f"Variación: {monto/100-1:.2%}")

def verificar():
    ciclo,_ = bellman_ford_arbitraje(MONEDAS,TASAS,"USD")
    assert ciclo == ["USD","PEN","EUR","USD"]
    assert bellman_ford_arbitraje(["A","B"],[("A","B",2),("B","A",.4)],"A")[0] is None
    print("Pruebas superadas.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--test", action="store_true", help="Ejecutar pruebas del ejercicio")
    args = parser.parse_args()
    if args.test:
        verificar()
    else:
        demo_bellman()
