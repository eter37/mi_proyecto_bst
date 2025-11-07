from controller.controller import Controller

if __name__ == "__main__":
    ctrl = Controller()
    ctrl.construir_arbol_inicial()
    print("\nÁrbol binario inicial:")
    ctrl.mostrar_arbol()

    print("\nBúsquedas de ejemplo:")
    ctrl.buscar("Fotos")
    ctrl.buscar("Notas.txt")
    ctrl.buscar("NoExiste")
