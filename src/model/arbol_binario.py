from .nodo import Nodo

class ArbolBinario:
    def __init__(self):
        self.raiz = None
        self.comparaciones = 0

    def _comparar(self, a: str, b: str) -> int:
        a_l, b_l = a.lower(), b.lower()
        if a_l < b_l: return -1
        elif a_l > b_l: return 1
        return 0

    def insertar(self, nombre: str, es_carpeta: bool) -> bool:
        self.comparaciones = 0
        nuevo = Nodo(nombre, es_carpeta)
        if self.raiz is None:
            self.raiz = nuevo
            return True
        return self._insertar_rec(self.raiz, nuevo)

    def _insertar_rec(self, actual, nuevo):
        self.comparaciones += 1
        comp = self._comparar(nuevo.nombre, actual.nombre)
        if comp == 0:
            return False
        elif comp < 0:
            if actual.izq is None:
                actual.izq = nuevo
                return True
            return self._insertar_rec(actual.izq, nuevo)
        else:
            if actual.der is None:
                actual.der = nuevo
                return True
            return self._insertar_rec(actual.der, nuevo)

    def buscar(self, nombre: str):
        self.comparaciones = 0
        return self._buscar_rec(self.raiz, nombre)

    def _buscar_rec(self, actual, nombre):
        if actual is None:
            return None
        self.comparaciones += 1
        comp = self._comparar(nombre, actual.nombre)
        if comp == 0:
            return actual
        elif comp < 0:
            return self._buscar_rec(actual.izq, nombre)
        else:
            return self._buscar_rec(actual.der, nombre)

    def eliminar(self, nombre: str):
        self.raiz, eliminado = self._eliminar_rec(self.raiz, nombre)
        return eliminado

    def _eliminar_rec(self, actual, nombre):
        if actual is None:
            return actual, False
        comp = self._comparar(nombre, actual.nombre)
        if comp < 0:
            actual.izq, eliminado = self._eliminar_rec(actual.izq, nombre)
        elif comp > 0:
            actual.der, eliminado = self._eliminar_rec(actual.der, nombre)
        else:
            # Caso encontrado
            if actual.izq is None:
                return actual.der, True
            elif actual.der is None:
                return actual.izq, True
            # Nodo con dos hijos: usar sucesor
            sucesor = self._min_nodo(actual.der)
            actual.nombre = sucesor.nombre
            actual.es_carpeta = sucesor.es_carpeta
            actual.der, _ = self._eliminar_rec(actual.der, sucesor.nombre)
            return actual, True
        return actual, eliminado

    def _min_nodo(self, nodo):
        actual = nodo
        while actual.izq is not None:
            actual = actual.izq
        return actual

    # Recorridos
    def inorden(self):
        return self._inorden_rec(self.raiz, [])

    def _inorden_rec(self, nodo, lista):
        if nodo:
            self._inorden_rec(nodo.izq, lista)
            lista.append(nodo.nombre)
            self._inorden_rec(nodo.der, lista)
        return lista
