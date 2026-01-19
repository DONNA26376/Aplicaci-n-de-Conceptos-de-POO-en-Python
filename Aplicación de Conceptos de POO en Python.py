# ==========================================
# PROGRAMA POO EN PYTHON
# Demuestra: Herencia, Encapsulación y Polimorfismo
# ==========================================

# -------- CLASE BASE --------
class Persona:
    """
    Clase base que representa a una persona.
    Aplica encapsulación usando atributos privados.
    """

    def __init__(self, nombre, edad):
        # Atributos encapsulados (privados)
        self.__nombre = nombre
        self.__edad = edad

    # Métodos getters (acceso controlado)
    def get_nombre(self):
        return self.__nombre

    def get_edad(self):
        return self.__edad

    # Método común que será sobrescrito (polimorfismo)
    def presentarse(self):
        return f"Hola, soy {self.__nombre} y tengo {self.__edad} años."


# -------- CLASE DERIVADA --------
class Estudiante(Persona):
    """
    Clase derivada que hereda de Persona.
    Demuestra herencia y polimorfismo.
    """

    def __init__(self, nombre, edad, carrera):
        # Llamada al constructor de la clase base
        super().__init__(nombre, edad)
        self.carrera = carrera

    # Método sobrescrito (polimorfismo)
    def presentarse(self):
        return f"Hola, soy {self.get_nombre()}, tengo {self.get_edad()} años y estudio {self.carrera}."


# -------- OTRA CLASE DERIVADA --------
class Docente(Persona):
    """
    Otra clase derivada para reforzar el polimorfismo.
    """

    def __init__(self, nombre, edad, materia):
        super().__init__(nombre, edad)
        self.materia = materia

    # Método sobrescrito (polimorfismo)
    def presentarse(self):
        return f"Hola, soy el profesor {self.get_nombre()} y enseño {self.materia}."


# -------- PROGRAMA PRINCIPAL --------
if __name__ == "__main__":
    # Creación de objetos (instancias)
    persona = Persona("Carlos", 40)
    estudiante = Estudiante("Ana", 20, "Ingeniería en Sistemas")
    docente = Docente("Luis", 45, "Matemáticas")

    # Lista de objetos para demostrar polimorfismo
    personas = [persona, estudiante, docente]

    # Uso del mismo método con distintos comportamientos
    for p in personas:
        print(p.presentarse())
