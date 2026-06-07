class Perro:
    """Un perro como objeto del mundo real."""

    def __init__(self, nombre, raza, edad):
        self.nombre = nombre  # atributo 1
        self.raza   = raza    # atributo 2
        self.edad   = edad    # atributo 3

    def ladrar(self):         # método 1
        print(self.nombre + " dice: Guau guau!")

    def comer(self, comida):  # método 2
        print(self.nombre + " está comiendo " + comida)

    def mostrar_info(self):   # método 3
        print("Nombre: " + self.nombre)
        print("Raza: "   + self.raza)
        print("Edad: "   + str(self.edad) + " años")


# Objeto 1
perro1 = Perro("Toby", "Labrador", 3)
perro1.mostrar_info()
perro1.ladrar()
perro1.comer("croquetas")

# Objeto 2
perro2 = Perro("Luna", "Poodle", 1)
perro2.mostrar_info()
perro2.ladrar()
perro2.comer("pollo")