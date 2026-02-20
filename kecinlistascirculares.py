class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class ListaCircular:
    def __init__(self):
        self.cabeza = None

    # Insertar al final
    def insertar(self, dato):
        nuevo = Nodo(dato)
        if not self.cabeza:
            self.cabeza = nuevo
            nuevo.siguiente = self.cabeza
        else:
            temp = self.cabeza
            while temp.siguiente != self.cabeza:
                temp = temp.siguiente
            temp.siguiente = nuevo
            nuevo.siguiente = self.cabeza

    # 1. Recorrer
    def recorrer(self):
        if not self.cabeza:
            print("Lista vacía")
            return
        temp = self.cabeza
        while True:
            print(temp.dato, end=" -> ")
            temp = temp.siguiente
            if temp == self.cabeza:
                break
        print()

    # 2. Buscar
    def buscar(self, valor):
        if not self.cabeza:
            return False
        temp = self.cabeza
        while True:
            if temp.dato == valor:
                return True
            temp = temp.siguiente
            if temp == self.cabeza:
                break
        return False

    # 3. Eliminar
    def eliminar(self, valor):
        if not self.cabeza:
            return
        temp = self.cabeza
        prev = None
        while True:
            if temp.dato == valor:
                if prev:
                    prev.siguiente = temp.siguiente
                else:
                    # eliminar cabeza
                    if temp.siguiente == self.cabeza:
                        self.cabeza = None
                    else:
                        # mover cabeza
                        ultimo = self.cabeza
                        while ultimo.siguiente != self.cabeza:
                            ultimo = ultimo.siguiente
                        self.cabeza = temp.siguiente
                        ultimo.siguiente = self.cabeza
                return
            prev = temp
            temp = temp.siguiente
            if temp == self.cabeza:
                break

    # 4. Ordenar
    def ordenar(self):
        if not self.cabeza:
            return
        lista = []
        temp = self.cabeza
        while True:
            lista.append(temp.dato)
            temp = temp.siguiente
            if temp == self.cabeza:
                break
        lista.sort()
        # reconstruir lista circular
        self.cabeza = None
        for dato in lista:
            self.insertar(dato)

    # 5. Mostrar
    def mostrar(self):
        self.recorrer()


# Ejemplo de uso
lc = ListaCircular()
lc.insertar(5)
lc.insertar(3)
lc.insertar(8)
lc.insertar(1)

print("Lista original:")
lc.mostrar()

print("Buscar 3:", lc.buscar(3))
lc.eliminar(8)
print("Después de eliminar 8:")
lc.mostrar()

lc.ordenar()
print("Lista ordenada:")
lc.mostrar()


































