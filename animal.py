#Jade Pacompia
class Animal:
    #Atributos = variables
    #Constructor
    #Métodos

    #Declarando Atributos = Propiedades = variables
    nombre = None
    edad = None
    especie = None
    color = None

    #Constructor
    def __init__(self, nombre, edad, especie, color):
        self.nombre = nombre
        self.edad = edad
        self.especie = especie
        self.color = color

   #Crear métodos
    def comer(self):
        print("Estoy Comiendo")

    def hacer_sonido(self):
        print("Estoy haciendo un sonido")

    def dormir(self):
        print("Estoy Durmiendo 💤💤💤") 