def imprimir_arbol_ascii(nodo, prefijo="", es_ultimo=True):
    if nodo is not None:
        conector = "└──" if es_ultimo else "├──"
        tipo = "[C]" if nodo.es_carpeta else "[A]"
        print(prefijo + conector + f" {nodo.nombre} {tipo}")
        prefijo_hijo = prefijo + ("    " if es_ultimo else "│   ")
        hijos = [nodo.izq, nodo.der]
        hijos_presentes = [h for h in hijos if h is not None]
        for i, hijo in enumerate(hijos_presentes):
            imprimir_arbol_ascii(hijo, prefijo_hijo, i == len(hijos_presentes) - 1)
