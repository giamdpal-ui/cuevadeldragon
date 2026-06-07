import time
import os

#Proyecto final
#Autor: Giampier

def mostrar_instrucciones():
    print("""
          
          =============================================
            BIENVENIDO A LA CUEVA DEL DRAGON
          ===========================================
          """)
    
    time.sleep(2)
        
    while True:
        print("¿Qué deseas hacer? (1. Entrar / 2. Huir)")
        opcion = input("> ")
        
        if opcion == "1":
            print("Respiras hondo y entras...")
            sala_bifurcacion()
            break
        elif opcion == "2":
            print("Huyes a casa. ¡Fin del juego!")
            break 
        else:
            print("Opción inválida. Por favor, escribe 1 o 2.")
    
    
def sala_bifurcacion():
    limpiar_pantalla()
    while True:
        print("¿Qué túnel eliges? (1. Izquierda / 2. Derecha)")
        opcion = input("> ")
        
        if opcion == "1":
            cuarto_tesoro()
            break
        elif opcion == "2":
            pozo_lava()
            break
        else:
            print("Opción inválida. Usa 1 o 2.")


def cuarto_tesoro():
    print("Entras la sala y encuentras un lugar de oro y joyas\n Eres rico, has ganado el juego")

def pozo_lava():
    print("Resbalas en el borde y caes en un pozo de lava ardiente, has muerto, fin del juego")

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

mostrar_instrucciones()
