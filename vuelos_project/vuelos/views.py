from django.shortcuts import render
from .bfs import buscar_solucion_BFS

def index(request):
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

    ciudades = list(conexiones.keys())
    resultado = None

    if request.method == "POST":
        inicio = request.POST.get("inicio")
        destino = request.POST.get("destino")

        nodo_solucion = buscar_solucion_BFS(conexiones, inicio, destino)

        if nodo_solucion:
            ruta = []
            nodo = nodo_solucion

            while nodo.get_padre():
                ruta.append(nodo.get_datos())
                nodo = nodo.get_padre()

            ruta.append(inicio)
            ruta.reverse()
            resultado = " → ".join(ruta)
        else:
            resultado = "No hay ruta disponible"

    return render(request, "index.html", {
        "ciudades": ciudades,
        "resultado": resultado
    })