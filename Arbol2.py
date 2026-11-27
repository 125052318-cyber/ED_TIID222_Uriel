class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None


def leer_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Por favor, ingresa un número entero válido.")


def agregar_hijos(nodo):
    respuesta = input(f"¿Quieres agregar un hijo a la izquierda de {nodo.valor}? (Y/N): ").strip().lower()
    if respuesta == "y":
        numero = leer_entero("¿Qué número quieres agregar a la izquierda? ")
        nodo.izquierdo = Nodo(numero)
        agregar_hijos(nodo.izquierdo)

    respuesta = input(f"¿Quieres agregar un hijo a la derecha de {nodo.valor}? (Y/N): ").strip().lower()
    if respuesta == "y":
        numero = leer_entero("¿Qué número quieres agregar a la derecha? ")
        nodo.derecho = Nodo(numero)
        agregar_hijos(nodo.derecho)


def imprimir_arbol(nodo, nivel=0, prefijo="Raiz: "):
    if nodo is not None:
        print("   " * nivel + prefijo + str(nodo.valor))
        imprimir_arbol(nodo.izquierdo, nivel + 1, "Izquierdo: ")
        imprimir_arbol(nodo.derecho, nivel + 1, "Derecho: ")


numero_raiz = leer_entero("¿Qué número quieres en la raíz? ")
raiz = Nodo(numero_raiz)
agregar_hijos(raiz)

print("\nÁRBOL BINARIO:")
imprimir_arbol(raiz)