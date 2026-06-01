# Clase Estudiante

class Estudiante:

    # Constructor con atributos
    def __init__(self, nombre, carrera, semestre):
        self.nombre = nombre
        self.carrera = carrera
        self.semestre = semestre

    # Método 1
    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Carrera:", self.carrera)
        print("Semestre:", self.semestre)

    # Método 2
    def estudiar(self):
        print(self.nombre, "está estudiando Programación Orientada a Objetos.")


# Creación de objetos

estudiante1 = Estudiante("Dennis", "Tecnologías de la Información y Comunicación", 2)
estudiante2 = Estudiante("María", "Ingeniería de Sistemas", 2)

# Uso de los objetos

print("===== ESTUDIANTE 1 =====")
estudiante1.mostrar_datos()
estudiante1.estudiar()

print("\n===== ESTUDIANTE 2 =====")
estudiante2.mostrar_datos()
estudiante2.estudiar()