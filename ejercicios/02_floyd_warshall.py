"""Floyd-Warshall: rutas entre almacenes

Calcula las distancias mínimas entre todos los pares y reconstruye la ruta de A a D.
Datos hipotéticos para el curso de Análisis de Algoritmos.
"""

import argparse
from math import inf

ALMACENES = "ABCD"
RUTAS = [("A","B",4), ("A","C",10), ("A","D",20),
         ("B","C",3), ("B","D",8), ("C","D",2), ("D","A",7)]

def floyd_warshall(vertices, aristas):
    """Distancias, siguiente salto y matrices de cada fase."""
    n = len(vertices)
    ix = {v:i for i,v in enumerate(vertices)}
    d = [[inf]*n for _ in range(n)]
    sig = [[None]*n for _ in range(n)]
    for i in range(n):
        d[i][i], sig[i][i] = 0, i
    for u,v,w in aristas:
        i,j = ix[u],ix[v]
        if w < d[i][j]:
            d[i][j],sig[i][j] = w,j
    fases = [("Inicial",[r.copy() for r in d])]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                candidato = d[i][k]+d[k][j]
                if candidato < d[i][j]:
                    d[i][j],sig[i][j] = candidato,sig[i][k]
        fases.append((vertices[k],[r.copy() for r in d]))
    if any(d[i][i] < 0 for i in range(n)):
        raise ValueError("Hay ciclo negativo: algunas distancias no están definidas")
    return d,sig,fases

def ruta_floyd(vertices,sig,origen,destino):
    i,j = vertices.index(origen),vertices.index(destino)
    if sig[i][j] is None:
        return []
    ruta = [vertices[i]]
    while i != j:
        i = sig[i][j]
        ruta.append(vertices[i])
    return ruta

def demo_floyd():
    print("\nFLOYD-WARSHALL | Rutas entre almacenes (minutos)")
    d,sig,fases = floyd_warshall(ALMACENES,RUTAS)
    for nombre,m in fases:
        print("Fase:",nombre, "\n    A   B   C   D")
        for v,fila in zip(ALMACENES,m):
            print(v,*(f"{'INF' if x==inf else x:>3}" for x in fila))
    print("Ruta A-D:", " -> ".join(ruta_floyd(ALMACENES,sig,"A","D")),d[0][3],"min")

def verificar():
    d,sig,_ = floyd_warshall(ALMACENES,RUTAS)
    assert d == [[0,4,7,9],[12,0,3,5],[9,13,0,2],[7,11,14,0]]
    assert ruta_floyd(ALMACENES,sig,"A","D")==list("ABCD")
    print("Pruebas superadas.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--test", action="store_true", help="Ejecutar pruebas del ejercicio")
    args = parser.parse_args()
    if args.test:
        verificar()
    else:
        demo_floyd()
