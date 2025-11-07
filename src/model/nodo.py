class Nodo:
    def __init__(self, nombre: str, es_carpeta: bool):
        self.nombre = nombre
        self.es_carpeta = es_carpeta
        self.izq = None
        self.der = None
