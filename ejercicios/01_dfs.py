"""DFS: detección de dependencias circulares

Detecta ciclos dirigidos entre componentes de software mediante colores y una pila de recursión.
Datos hipotéticos para el curso de Análisis de Algoritmos.
"""

import argparse

GRAFO = {
    "UI": ["Pedidos", "Auth"],
    "Pedidos": ["Inventario"],
    "Inventario": ["Repositorio"],
    "Repositorio": ["Pedidos"],
    "Auth": [],
}

def dfs_ciclo(grafo):
    """Devuelve primer ciclo dirigido, orden de descubrimiento y traza."""
    color = {v: 0 for v in grafo}  # 0 blanco, 1 gris, 2 negro
    pila, orden, traza = [], [], []
    def visitar(u):
        color[u] = 1
        pila.append(u)
        orden.append(u)
        traza.append(("entra", u, pila.copy()))
        for v in grafo[u]:
            if color[v] == 1:
                traza.append(("retroceso", v, pila.copy()))
                return pila[pila.index(v):] + [v]
            if color[v] == 0:
                ciclo = visitar(v)
                if ciclo:
                    return ciclo
        pila.pop()
        color[u] = 2
        traza.append(("sale", u, pila.copy()))
        return None
    for u in grafo:
        if color[u] == 0:
            ciclo = visitar(u)
            if ciclo:
                return ciclo, orden, traza
    return None, orden, traza

def demo_dfs():
    ciclo,orden,traza = dfs_ciclo(GRAFO)
    print("\nDFS | Dependencias circulares")
    for evento,u,pila in traza: print(evento, u, "|", " -> ".join(pila))
    print("Orden:", " -> ".join(orden))
    print("Ciclo:", " -> ".join(ciclo or []))
    corregido = {u:vs.copy() for u,vs in GRAFO.items()}
    corregido["Repositorio"] = []
    print("Al retirar Repositorio -> Pedidos:", dfs_ciclo(corregido)[0])

def verificar():
    ciclo,*_ = dfs_ciclo(GRAFO)
    assert ciclo == ["Pedidos","Inventario","Repositorio","Pedidos"]
    assert dfs_ciclo({"a":["b"],"b":[]})[0] is None
    print("Pruebas superadas.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--test", action="store_true", help="Ejecutar pruebas del ejercicio")
    args = parser.parse_args()
    if args.test:
        verificar()
    else:
        demo_dfs()
