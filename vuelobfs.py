from arbol import Nodo

def buscar_solucion_BFS(conexiones, estado_inicial, solucion):
    solucionado = False
    nodos_visitados = []
    nodos_frontera = []

    nodoInicial = Nodo(estado_inicial)
    nodos_frontera.append(nodoInicial)

    while (not solucionado) and len(nodos_frontera) != 0:
        nodo = nodos_frontera[0]
        nodos_visitados.append(nodos_frontera.pop(0))

        if nodo.get_datos() == solucion:
            return nodo
        else:
            dato_nodo = nodo.get_datos()
            lista_hijos = []

            for un_hijo in conexiones[dato_nodo]:
                hijo = Nodo(un_hijo)
                hijo.set_padre(nodo)

                if not hijo.en_lista(nodos_visitados) and not hijo.en_lista(nodos_frontera):
                    nodos_frontera.append(hijo)

                lista_hijos.append(hijo)

            nodo.set_hijos(lista_hijos)

    return None


if __name__ == "__main__":
    conexiones = {
        'Jiloyork': {'Celaya', 'CDMX', 'Queretaro', 'Sinaloa'},
        'Sonora': {'Zacatecas', 'Sinaloa'},
        'Guanajuato': {'Aguascalientes'},
        'Oaxaca': {'Queretaro'},
        'Sinaloa': {'Celaya', 'Sonora', 'Jiloyork', 'Monterrey', 'Queretaro'},
        'CDMX': {'Monterrey', 'Jiloyork'},
        'Celaya': {'Jiloyork', 'Sinaloa'},
        'Zacatecas': {'Sonora', 'Monterrey', 'Queretaro'},
        'Monterrey': {'Zacatecas', 'Sinaloa', 'CDMX'},
        'Tamaulipas': {"Queretaro"},
        'Queretaro': {'Tamaulipas', 'Zacatecas', 'Sinaloa', 'Jiloyork', 'Oaxaca'},
        'Aguascalientes': {'Guanajuato'}
    }

    # 🔥 Mostrar ciudades disponibles
    print("Ciudades disponibles:")
    for ciudad in conexiones:
        print("-", ciudad)

    # 🔥 Entrada dinámica
    estado_inicial = input("\nIngresa la ciudad de inicio: ")
    solucion = input("Ingresa la ciudad destino: ")

    # Validación
    if estado_inicial not in conexiones or solucion not in conexiones:
        print("❌ Ciudad inválida")
    else:
        nodo_solucion = buscar_solucion_BFS(conexiones, estado_inicial, solucion)

        if nodo_solucion is None:
            print("❌ No se encontró una ruta")
        else:
            resultado = []
            nodo = nodo_solucion

            while nodo.get_padre() is not None:
                resultado.append(nodo.get_datos())
                nodo = nodo.get_padre()

            resultado.append(estado_inicial)
            resultado.reverse()

            print("\n✅ Ruta encontrada:")
            print(resultado)