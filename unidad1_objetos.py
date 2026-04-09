# ===============================
# STRUCT / RECORD (usando dict)
# ===============================

print("===== STRUCT / RECORD =====")

estudiante1 = {"nombre": "Ana", "edad": 20, "promedio": 4.5}
estudiante2 = {"nombre": "Luis", "edad": 22, "promedio": 3.8}
estudiante3 = {"nombre": "Carlos", "edad": 21, "promedio": 4.2}

estudiantes = [estudiante1, estudiante2, estudiante3]

print("\nLista de estudiantes:")
for e in estudiantes:
    print(e)

estudiantes[1]["promedio"] = 4.0

print("\nDespués de modificar promedio:")
for e in estudiantes:
    print(e)


# ===============================
# CLASES (POO)
# ===============================

print("\n===== CLASES =====")

class Estudiante:
    def __init__(self, nombre, edad, promedio):
        self.nombre = nombre
        self.edad = edad
        self.promedio = promedio

    def mostrarInfo(self):
        print(f"Nombre: {self.nombre}, Edad: {self.edad}, Promedio: {self.promedio}")

    def setPromedio(self, nuevo):
        self.promedio = nuevo


e1 = Estudiante("Ana", 20, 4.5)
e2 = Estudiante("Luis", 22, 3.8)
e3 = Estudiante("Carlos", 21, 4.2)

lista_objetos = [e1, e2, e3]

print("\nLista de objetos:")
for e in lista_objetos:
    e.mostrarInfo()

e2.setPromedio(4.1)

print("\nDespués de modificar:")
for e in lista_objetos:
    e.mostrarInfo()


# ===============================
# INTEGRACIÓN
# ===============================

print("\n===== INTEGRACIÓN =====")

sudoku = {
    "tablero": [
        [5,3,4,6,7,8,9,1,2],
        [6,7,2,1,9,5,3,4,8],
        [1,9,8,3,4,2,5,6,7],
        [8,5,9,7,6,1,4,2,3],
        [4,2,6,8,5,3,7,9,1],
        [7,1,3,9,2,4,8,5,6],
        [9,6,1,5,3,7,2,8,4],
        [2,8,7,4,1,9,6,3,5],
        [3,4,5,2,8,6,1,7,9]
    ],
    "valido": True
}

print("Sudoku como estructura:")
print(sudoku)