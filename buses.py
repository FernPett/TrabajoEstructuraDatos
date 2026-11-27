CLIENTES_FILE = "clientes.dat"

from typing import Optional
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

    def __str__(self) -> str:
        return str(self.id_cliente) + "," + self.rut + "," + self.nombres + "," + self.apellido_paterno + "," + self.apellido_materno + "," + self.contacto

    def getClientInfo(self)->str:
        return f"""
                {Fore.YELLOW}ID: {self.id_cliente}
                {Fore.YELLOW}RUT: {self.rut}
                {Fore.YELLOW}Nombre: {self.nombres}
                {Fore.YELLOW}Apellido Paterno: {self.apellido_paterno}
                {Fore.YELLOW}Apellido Materno: {self.apellido_materno}
                {Fore.YELLOW}Contacto: {self.contacto}
                """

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
        displayMenuClientes()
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

## FUNCIONES GENERALES
def getNonEmptyValue(message:str)->str:
    value = input(message)
    if value is None or len(value) == 0:
        return getNonEmptyValue(message)

    return value

def continuePrompt()->None:
    input(Fore.WHITE + "Presione cualquier tecla para continuar.")

def createFile(file:str)->None:
    with open(file, "a", encoding="utf-8"):
        pass

## FUNCIONES DE CLIENTES
def registrarCliente(rut:str, nombres:str, apellido_paterno:str, apellido_materno:str, contacto:str)->None:
    with open(CLIENTES_FILE, "r", encoding="utf-8") as file:
        ultimaLinea = None
        for line in file:
            rutTest = line.split(",")[1].upper()
            if rutTest == rut.upper():
                raise Exception("El RUT ya existe.")

            ultimaLinea = line

        id = 0
        if ultimaLinea is not None:
            split = ultimaLinea.split(",")
            id = int(split[0])

    with open(CLIENTES_FILE, "a", encoding="utf-8") as file:
        cliente = Cliente(id, rut, nombres, apellido_paterno, apellido_materno, contacto)
        file.write(str(cliente))

def buscarCliente(rut:str)->Cliente | None:
    with open(CLIENTES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            split = line.split(",")
            rutTest = split[1].upper()
            if rutTest == rut.upper():
                return getClientFromString(line)

    return None

def getClientFromString(line:str)->Cliente:
    split = line.split(",")
    rutTest = split[1]
    id = split[0]
    nombre = split[2]
    apellidoPaterno = split[3]
    apellidoMaterno = split[4]
    contacto = split[5]

    return Cliente(int(id), rutTest, nombre, apellidoPaterno, apellidoMaterno, contacto)

def getAllClientes()->list[Cliente]:
    clientes = []
    with open(CLIENTES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            clientes.append(getClientFromString(line))

    return clientes


def displayMenuClientes():
    os.system("cls")
    print(Fore.YELLOW + Style.BRIGHT + "RutaSur Transportes | Clientes" + Style.RESET_ALL)
    print(Fore.CYAN + "1. " + Fore.WHITE + "Registrar cliente")
    print(Fore.CYAN + "2. " + Fore.WHITE + "Buscar cliente")
    print(Fore.CYAN + "3. " + Fore.WHITE + "Lista de clientes")
    print(Fore.CYAN + "4. " + Fore.WHITE + "Volver")
    print()

    opcion = input(Fore.WHITE + "Seleccione una opción: ")

    if opcion == "1":
        rut = getNonEmptyValue(Fore.WHITE + "Ingrese el RUT del cliente: ")
        nombre = getNonEmptyValue(Fore.WHITE + "Ingrese el nombre del cliente: ")
        apellidoPaterno = getNonEmptyValue(Fore.WHITE + "Ingrese el apellido paterno del cliente: ")
        apellidoMaterno = getNonEmptyValue(Fore.WHITE + "Ingrese el apellido materno del cliente: ")
        contacto = getNonEmptyValue(Fore.WHITE + "Ingrese el contacto del cliente: ")

        try:
            registrarCliente(rut, nombre, apellidoPaterno, apellidoMaterno, contacto)
            print(Fore.GREEN + "El cliente ha sido registrado.")
        except Exception:
            print(Fore.RED + "Ese RUT ya existe en los registros.")

        continuePrompt()
        displayMenuClientes()
    elif opcion == "2":
        rut = getNonEmptyValue(Fore.WHITE + "Ingrese el RUT del cliente a buscar: ")
        cliente = buscarCliente(rut)
        if cliente is None:
            print(Fore.RED + "Ese cliente no se ha encontrado.")
        else:
            print(cliente.getClientInfo())

        continuePrompt()
        displayMenuClientes()
    elif opcion == "3":
        for cliente in getAllClientes():
            print(cliente.getClientInfo())
            print()

        continuePrompt()
        displayMenuClientes()
    elif opcion == "4":
        displayMenuPrincipal()

createFile(CLIENTES_FILE)
displayMenuPrincipal()
