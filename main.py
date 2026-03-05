#Jade Pacompia
from perro import Perro
from gato import Gato

def principal():
    print("==========================================")
    print("Jade Pacompia") 
    print("PROGRAMACIÓN ORIENTADA A OBJETOS 🐝")
    print("==========================================")

    # Primer perro 
    perrito = Perro("Hachiko", 1, "Chusco", "Cafe")
    print(perrito.nombre)
    print(perrito.edad)
    perrito.comer()

    # Segundo perro
    perrito2 = Perro("Lulu", 6, "Pequeñito", "blanco")
    print(perrito2.nombre)
    perrito2.comer()
    perrito2.dormir()

    # El gato
    gatito = Gato("Pelusa", 3, "Angora", "Blanco", 3)
    gatito.maullar()
    gatito.set_cantidad_patas(4)
    gatito.mostrar_catidad_patas()

principal()