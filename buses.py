CLIENTES_FILE = "clientes.csv"
BUSES_FILE = "buses.csv"
CIUDADES = ["Concepción", "Chillán", "Linares", "Talca", "Rancagua", "Santiago"]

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

    def __str__(self) -> str:
        return str(self.id_bus) + "," + self.patente + "," + str(self.capacidad) + "," + str(self.estado.value)

    def getBusInfo(self)->str:
        return f"""
                {Fore.YELLOW}ID: {self.id_bus}
                {Fore.YELLOW}RUT: {self.patente}
                {Fore.YELLOW}Capacidad: {self.capacidad}
                {Fore.YELLOW}Estado: {self.estado.name}
                """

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
        displayMenuBuses()
    elif opcion == "3":
        i = 0
        for ciudad in CIUDADES:
            print(Fore.CYAN + str(i) + "." + Fore.WHITE + ciudad)

        continuePrompt()
        displayMenuPrincipal()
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

def getNonEmptyInteger(message:str)->int:
    value = input(message)
    if value is None or len(value) == 0:
        return getNonEmptyInteger(message)

    try:
        intValue = int(value)
    except ValueError:
        return getNonEmptyInteger(message)

    return intValue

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

## FUNCIONES DE BUSES
def registrarBus(patente:str, capacidad:int, estado:EstadoBus)->None:
    with open(BUSES_FILE, "r", encoding="utf-8") as file:
        ultimaLinea = None
        for line in file:
            patenteTest = line.split(",")[1].upper()
            if patenteTest == patente.upper():
                raise Exception("La patente ya existe.")

            ultimaLinea = line

        id = 0
        if ultimaLinea is not None:
            split = ultimaLinea.split(",")
            id = int(split[0])

    with open(BUSES_FILE, "a", encoding="utf-8") as file:
        bus = Bus(id, patente, capacidad, estado)
        file.write(str(bus))

def buscarBus(patente:str)->Bus | None:
    with open(BUSES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            split = line.split(",")
            patenteTest = split[1].upper()
            if patenteTest == patente.upper():
                return getBusFromString(line)

    return None

def getBusFromString(line:str)->Bus:
    split = line.split(",")
    patenteTest = split[1]
    id = split[0]
    capacidad = int(split[2])
    estado = EstadoBus(int(split[3]))

    return Bus(int(id), patenteTest, capacidad, estado)

def getAllBuses()->list[Bus]:
    buses = []
    with open(BUSES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            buses.append(getBusFromString(line))

    return buses

def displayMenuBuses():
    os.system("cls")
    print(Fore.YELLOW + Style.BRIGHT + "RutaSur Transportes | Buses" + Style.RESET_ALL)
    print(Fore.CYAN + "1. " + Fore.WHITE + "Registrar bus")
    print(Fore.CYAN + "2. " + Fore.WHITE + "Buscar bus")
    print(Fore.CYAN + "3. " + Fore.WHITE + "Lista de bus")
    print(Fore.CYAN + "4. " + Fore.WHITE + "Volver")
    print()

    opcion = input(Fore.WHITE + "Seleccione una opción: ")

    if opcion == "1":
        patente = getNonEmptyValue(Fore.WHITE + "Ingrese la patente del bus: ")
        capacidad = getNonEmptyInteger(Fore.WHITE + "Ingrese la capacidad del bus: ")

        try:
            registrarBus(patente, capacidad, EstadoBus.DISPONIBLE)
            print(Fore.GREEN + "El bus ha sido registrado.")
        except Exception:
            print(Fore.RED + "Esa patente ya existe en los registros.")

        continuePrompt()
        displayMenuBuses()
    elif opcion == "2":
        patente = getNonEmptyValue(Fore.WHITE + "Ingrese la patente del bus a buscar: ")
        bus = buscarBus(patente)
        if bus is None:
            print(Fore.RED + "Ese bus no se ha encontrado.")
        else:
            print(bus.getBusInfo())

        continuePrompt()
        displayMenuBuses()
    elif opcion == "3":
        for bus in getAllBuses():
            print(bus.getBusInfo())
            print()

        continuePrompt()
        displayMenuBuses()
    elif opcion == "4":
        displayMenuPrincipal()

# Funciones de Ciudades

createFile(CLIENTES_FILE)
createFile(BUSES_FILE)
displayMenuPrincipal()
