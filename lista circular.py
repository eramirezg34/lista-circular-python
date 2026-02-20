class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class ListaCircular:
    def __init__(self):
        self.cabeza = None

    # 1. Inserción
    def insertar(self, dato):
        nuevo = Nodo(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
            nuevo.siguiente = self.cabeza
        else:
            temp = self.cabeza
            while temp.siguiente != self.cabeza:
                temp = temp.siguiente
            temp.siguiente = nuevo
            nuevo.siguiente = self.cabeza

    # 2. Recorrer
    def recorrer(self):
        if self.cabeza is None:
            print("Lista vacía")
            return
        temp = self.cabeza
        while True:
            print(temp.dato, end=" -> ")
            temp = temp.siguiente
            if temp == self.cabeza:
                break
        print("(regresa al inicio)")

    # 3. Buscar
    def buscar(self, valor):
        if self.cabeza is None:
            return None
        temp = self.cabeza
        while True:
            if temp.dato == valor:
                return temp
            temp = temp.siguiente
            if temp == self.cabeza:
                break
        return None

    # 4. Eliminar
    def eliminar(self, valor):
        if self.cabeza is None:
            return

        actual = self.cabeza
        previo = None

        while True:
            if actual.dato == valor:
                if previo is None:  # eliminar cabeza
                    temp = self.cabeza
                    while temp.siguiente != self.cabeza:
                        temp = temp.siguiente
                    if self.cabeza == self.cabeza.siguiente:  # solo un nodo
                        self.cabeza = None
                    else:
                        temp.siguiente = self.cabeza.siguiente
                        self.cabeza = self.cabeza.siguiente
                else:
                    previo.siguiente = actual.siguiente
                return
            previo = actual
            actual = actual.siguiente
            if actual == self.cabeza:
                break

    # 5. Longitud
    def longitud(self):
        if self.cabeza is None:
            return 0
        temp = self.cabeza
        contador = 0
        while True:
            contador += 1
            temp = temp.siguiente
            if temp == self.cabeza:
                break
        return contador


# -------------------------------
# Ejemplo de uso
# -------------------------------
lista = ListaCircular()

# Inserción
lista.insertar(10)
lista.insertar(20)
lista.insertar(30)

print("Lista inicial:")
lista.recorrer()

# Buscar
nodo = lista.buscar(20)
print("Elemento encontrado:", nodo.dato if nodo else "No está en la lista")

# Longitud
print("La lista tiene", lista.longitud(), "elementos")

# Eliminar
lista.eliminar(20)
print("Lista después de eliminar 20:")
lista.recorrer()

lista.eliminar(10)
print("Lista después de eliminar 10:")
lista.recorrer()
