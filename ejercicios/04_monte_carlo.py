"""Monte Carlo: plazo de un proyecto de software

Estima la probabilidad de completar tres etapas antes de un plazo y compara con el resultado exacto del modelo.
Datos hipotéticos para el curso de Análisis de Algoritmos.
"""

import argparse
from math import sqrt, prod
from random import Random
from itertools import product
from collections import Counter

TAREAS = [
    ("Análisis", [(2,.20),(3,.60),(4,.20)]),
    ("Implementación", [(5,.25),(7,.50),(10,.25)]),
    ("Pruebas", [(2,.25),(4,.50),(6,.25)]),
]

def monte_carlo(n=10000,semilla=42,plazo=13):
    if n <= 0: raise ValueError("n debe ser positivo")
    rng = Random(semilla)
    conteo = Counter()
    primeros = []
    for k in range(n):
        dias = [rng.choices([x for x,p in opciones],
                            weights=[p for x,p in opciones],k=1)[0]
                for _,opciones in TAREAS]
        total = sum(dias)
        conteo[total] += 1
        if k < 5: primeros.append((dias,total,total<=plazo))
    exitos = sum(v for t,v in conteo.items() if t<=plazo)
    p = exitos/n
    error = sqrt(p*(1-p)/n)
    exacta = sum(prod(p for _,p in c)
                 for c in product(*(op for _,op in TAREAS))
                 if sum(x for x,_ in c)<=plazo)
    return exitos,p,error,exacta,conteo,primeros

def demo_mc(n,semilla,plazo):
    print("\nMONTE CARLO | Plazo de un proyecto")
    exitos,p,se,exacta,conteo,primeros = monte_carlo(n,semilla,plazo)
    for i,(dias,t,ok) in enumerate(primeros,1): print(i,dias,t,"cumple" if ok else "no cumple")
    print("Simulaciones:",n,"Semilla:",semilla,"Plazo:",plazo)
    print(f"Éxitos: {exitos}; estimación: {p:.2%}; exacta del modelo: {exacta:.2%}")
    print(f"Error estándar: {se:.4%}; IC aprox. 95%: [{max(0,p-1.96*se):.2%}, {min(1,p+1.96*se):.2%}]")
    print("Distribución:",dict(sorted(conteo.items())))

def verificar():
    _,p,se,exacta,_,_ = monte_carlo()
    assert abs(p-exacta)<3*se
    print("Pruebas superadas.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, default=10000)
    parser.add_argument("--semilla", type=int, default=42)
    parser.add_argument("--plazo", type=int, default=13)
    parser.add_argument("--test", action="store_true", help="Ejecutar pruebas del ejercicio")
    args = parser.parse_args()
    if args.test:
        verificar()
    else:
        demo_mc(args.n, args.semilla, args.plazo)
