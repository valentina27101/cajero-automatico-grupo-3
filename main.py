import csv
import os
from ast import While
from funciones import menu
from funciones import usuario_nuevo
from colores import bienvenido_al_atm
from colores import pregunta_si_es_usuario_nuevo_o_no
from colores import spinner
from colores import limpiar_pantalla
from funciones import espera
from colores import despedida
from funciones import verificar_usuario
from funciones import validar_pin
from funciones import validar_numero_de_cedula



bienvenido_al_atm()
#espera()
limpiar_pantalla()
#spinner()


while True:
    pregunta_si_es_usuario_nuevo_o_no()
    respuesta = input("si o no: ")
    if respuesta == "no":
        pin = validar_pin()
        cedula = validar_numero_de_cedula()
        print(f"Hola, {verificar_usuario(cedula, pin)} bienvenido a su ATM de confianza")

        print("bienvenido de nuevo")
        menu()
        despedida()
        


    elif respuesta == "si":
        usuario_nuevo()
        print("bienvenido a su atm de confianza")
        menu()
        despedida()

        
    else:
        print("Opcion no valida")
        
    break

