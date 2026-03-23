class Nodo:
    def __init__(self, datos):
        self.datos = datos
        self.hijos = []
        self.padre = None

    def get_datos(self):
        return self.datos

    def get_padre(self):
        return self.padre

    def set_padre(self, padre):
        self.padre = padre

    def en_lista(self, lista_nodos):
        return any(n.get_datos() == self.datos for n in lista_nodos)


def buscar_solucion_BFS(conexiones, inicio, destino):
    nodos_visitados = []
    nodos_frontera = [Nodo(inicio)]

    while nodos_frontera:
        nodo = nodos_frontera.pop(0)
        nodos_visitados.append(nodo)

        if nodo.get_datos() == destino:
            return nodo

        for hijo_nombre in conexiones[nodo.get_datos()]:
            hijo = Nodo(hijo_nombre)
            hijo.set_padre(nodo)

            if not hijo.en_lista(nodos_visitados) and not hijo.en_lista(nodos_frontera):
                nodos_frontera.append(hijo)

    return None