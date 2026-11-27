from enum import Enum
from datetime import date, time
import os
from colorama import Back, Fore, Style, just_fix_windows_console

class Cliente:
    def __init__(self, id_cliente:int, rut:str, nombres:str, apellido_paterno:str, apellido_materno:str, contacto:str) -> None:
        self.id_cliente = id_cliente
        self.rut = rut
        self.nombres = nombres
        self.apellido_paterno = apellido_paterno
        self.apellido_materno = apellido_materno
        self.contacto = contacto

class EstadoBus(Enum):
    DISPONIBLE = 1
    EN_VIAJE = 2
    MANTENCION = 3

class Bus:
    def __init__(self, id_bus:int, patente:str, capacidad:int, estado:EstadoBus) -> None:
        self.id_bus = id_bus
        self.patente = patente
        self.capacidad = capacidad
        self.estado = estado

class Ciudad:
    def __init__(self, id_ciudad:int, nombre:str, posicion:int) -> None:
        self.id_ciudad = id_ciudad
        self.nombre = nombre
        self.posicion = posicion

class Viaje:
    def __init__(self, id_viaje:int, id_bus:int, fecha:date, hora:time, id_origen:int, id_destino:int, tarifa_base:int) -> None:
        self.id_viaje = id_viaje
        self.id_bus = id_bus
        self.fecha = fecha
        self.hora = hora
        self.id_origen = id_origen
        self.id_destino = id_destino
        self.tarifa_base = tarifa_base

class EstadoPasaje(Enum):
    VALIDO = 1
    ANULADO = 2

class Pasaje:
    def __init__(self, id_pasaje:int, id_viaje:int, id_cliente:int, id_origen:int, id_destino:int, asiento:int, valor:int, estado:EstadoPasaje) -> None:
        self.id_pasaje = id_pasaje
        self.id_viaje = id_viaje
        self.id_cliente = id_cliente
        self.id_origen = id_origen
        self.id_destino = id_destino
        self.asiento = asiento
        self.valor =  valor
        self.estado = estado

just_fix_windows_console()

def displayMenuPrincipal():
    os.system("cls")
    print(Fore.YELLOW + Style.BRIGHT + "RutaSur Transportes" + Style.RESET_ALL)
    print(Fore.CYAN + "1. " + Fore.WHITE + "Clientes")
    print(Fore.CYAN + "2. " + Fore.WHITE + "Buses")
    print(Fore.CYAN + "3. " + Fore.WHITE + "Ciudades")
    print(Fore.CYAN + "4. " + Fore.WHITE + "Viajes")
    print(Fore.CYAN + "5. " + Fore.WHITE + "Pasajes")
    print()

    opcion = input(Fore.WHITE + "Seleccione una opción: ")

    if opcion == "1":
        # TODO agregar opcion clientes
        print()
    elif opcion == "2":
        # TODO agregar buses
        print()
    elif opcion == "3":
        # TODO agregar ciudades
        print()
    elif opcion == "4":
        # TODO agregar viajes
        print()
    elif opcion == "5":
        # TODO agregar pasajes
        print()
    else:
        displayMenuPrincipal()

displayMenuPrincipal()
