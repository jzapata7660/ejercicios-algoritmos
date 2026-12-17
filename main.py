"""Menú interactivo para ejecutar los cuatro ejercicios y sus pruebas."""

from pathlib import Path
import subprocess
import sys

CARPETA = Path(__file__).resolve().parent / "ejercicios"
EJERCICIOS = {
    "1": ("DFS", "01_dfs.py"),
    "2": ("Floyd-Warshall", "02_floyd_warshall.py"),
    "3": ("Bellman-Ford", "03_bellman_ford.py"),
    "4": ("Monte Carlo", "04_monte_carlo.py"),
}


def ejecutar(archivo, prueba=False):
    comando = [sys.executable, "-u", str(CARPETA / archivo)]
    if prueba:
        comando.append("--test")
    resultado = subprocess.run(comando, check=False)
    if resultado.returncode != 0:
        print(f"El ejercicio terminó con código de salida {resultado.returncode}.")
    return resultado.returncode == 0


def menu():
    while True:
        print("\n======== ANÁLISIS DE ALGORITMOS ========")
        for opcion, (nombre, _) in EJERCICIOS.items():
            print(f"{opcion}. {nombre}")
        print("5. Ejecutar todas las pruebas")
        print("0. Salir")

        opcion = input("Elige una opción: ").strip()
        if opcion == "0":
            print("Hasta luego.")
            break

        if opcion == "5":
            resultados = []
            for nombre, archivo in EJERCICIOS.values():
                print(f"\n--- {nombre} ---", flush=True)
                resultados.append(ejecutar(archivo, prueba=True))
            print(f"\nPruebas superadas: {sum(resultados)}/{len(resultados)}")
        elif opcion in EJERCICIOS:
            nombre, archivo = EJERCICIOS[opcion]
            while True:
                print(f"\n--- {nombre} ---")
                print("1. Ejecutar ejercicio")
                print("2. Ejecutar pruebas")
                print("0. Volver al menú")
                accion = input("Elige una opción: ").strip()

                if accion == "0":
                    break
                if accion in ("1", "2"):
                    print(flush=True)
                    ejecutar(archivo, prueba=accion == "2")
                    input("\nPresiona Enter para regresar...")
                    break
                print("Opción no válida.")
            continue
        else:
            print("Opción no válida.")
            continue

        input("\nPresiona Enter para regresar...")


if __name__ == "__main__":
    try:
        menu()
    except (EOFError, KeyboardInterrupt):
        print("\nHasta luego.")
