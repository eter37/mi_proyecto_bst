from model.arbol_binario import ArbolBinario
from view.console_view import imprimir_arbol_ascii

class Controller:
    def __init__(self):
        self.arbol = ArbolBinario()

    def construir_arbol_inicial(self):
        datos = [
            ("Documentos", True), ("Imágenes", True), ("Videos", True),
            ("Proyectos", True), ("README.md", False), ("Informe.pdf", False),
            ("Fotos", True), ("Vacaciones", True), ("Trabajo", True),
            ("Notas.txt", False), ("Audio.mp3", False), ("Backup", True),
            ("Presentacion.pptx", False), ("Borradores", True)
        ]
        for nombre, es_carpeta in datos:
            self.arbol.insertar(nombre, es_carpeta)

    def mostrar_arbol(self):
        imprimir_arbol_ascii(self.arbol.raiz)

    def buscar(self, nombre):
        resultado = self.arbol.buscar(nombre)
        if resultado:
            print(f"✅ '{nombre}' encontrado ({'Carpeta' if resultado.es_carpeta else 'Archivo'}). Comparaciones: {self.arbol.comparaciones}")
        else:
            print(f"❌ '{nombre}' no encontrado. Comparaciones: {self.arbol.comparaciones}")
