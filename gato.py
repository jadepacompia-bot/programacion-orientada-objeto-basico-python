#Jade Pacompia
from animal import Animal

class Gato(Animal):
    peso = None
    __cantidad_patas = None 

    def __init__(self, nombre, edad, especie, color, peso):
        super().__init__(nombre, edad, especie, color)
        self.peso = peso

    def set_cantidad_patas(self, cantidad_patas):
        self.__cantidad_patas = cantidad_patas

    def maullar(self):
        print(f"El gatito de nombre {self.nombre}, con {self.edad} años de edad, de color {self.color}, de especie {self.especie} y de {self.peso} kg de peso esta maullando 🐱🐱🐱")

    def mostrar_catidad_patas(self): 
        print(f"la catidad de patas es {self.__cantidad_patas}")