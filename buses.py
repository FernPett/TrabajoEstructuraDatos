from cmath import e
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

    def __str__(self) -> str:
        return self.nombre

class Viaje:
    def __init__(self, id_viaje:int, id_bus:int, fecha:date, hora:time, id_origen:int, id_destino:int, tarifa_base:int) -> None:
        self.id_viaje = id_viaje
        self.id_bus = id_bus
        self.fecha = fecha
        self.hora = hora
        self.id_origen = id_origen
        self.id_destino = id_destino
        self.tarifa_base = tarifa_base

    def __str__(self) -> str:
        return str(self.id_viaje) + "," + str(self.id_bus) + "," + str(self.fecha) + "," + str(self.hora) + "," + str(self.id_origen) + "," + str(self.id_destino) + "," + str(self.tarifa_base)

    def getViajeInfo(self)->str:
        patenteBus = buscarBusById(self.id_bus)
        origen = CIUDADES[self.id_origen]
        destino = CIUDADES[self.id_destino]
        return f"""
                {Fore.YELLOW}ID: {self.id_viaje}
                {Fore.YELLOW}Bus: {patenteBus.patente}
                {Fore.YELLOW}Fecha: {str(self.fecha)}
                {Fore.YELLOW}Hora: {str(self.hora)}
                {Fore.YELLOW}Recorrido: {origen.nombre}-{destino.nombre}
                {Fore.YELLOW}Tarifa base: {self.tarifa_base}
                """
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

CLIENTES_FILE = "clientes.csv"
BUSES_FILE = "buses.csv"
CIUDADES = [Ciudad(0, "Concepción", 0), Ciudad(1, "Chillán", 1), Ciudad(2, "Linares", 2), Ciudad(3, "Talca", 3), Ciudad(4, "Rancagua", 4), Ciudad(5, "Santiago", 5)]
VIAJES_FILE = "viajes.csv"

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
            print(Fore.CYAN + str(i) + "." + Fore.WHITE + str(ciudad))

        continuePrompt()
        displayMenuPrincipal()
    elif opcion == "4":
        displayMenuViajes()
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

def buscarBusById(id:int)->Bus | None:
    with open(BUSES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            split = line.split(",")
            testId = int(split[0])
            if testId == id:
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

# Funciones de Viajes
def registrarViaje(bus:Bus, fecha:date, hora:time, origen:Ciudad, destino:Ciudad, tarifa_base:int)->None:
    with open(VIAJES_FILE, "r", encoding="utf-8") as file:
        ultimaLinea = None
        for line in file:
            ultimaLinea = line

        id = 0
        if ultimaLinea is not None:
            split = ultimaLinea.split(",")
            id = int(split[0])

    with open(VIAJES_FILE, "a", encoding="utf-8") as file:
        viaje = Viaje(id, bus.id_bus, fecha, hora, origen.id_ciudad, destino.id_ciudad, tarifa_base)
        file.write(str(viaje))

def buscarViaje(bus:Bus)->Viaje | None:
    with open(VIAJES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            split = line.split(",")
            busTest = int(split[1])
            if busTest == bus.id_bus:
                return getViajeFromString(line)

    return None

def getViajeFromString(line:str)->Viaje:
    split = line.split(",")
    busId = int(split[1])
    id = int(split[0])
    fecha = date.fromisoformat(split[2])
    hora = time.fromisoformat(split[3])
    id_origen = int(split[4])
    id_destino = int(split[5])
    tarifa_base = int(split[6])

    return Viaje(id, busId, fecha, hora, id_origen, id_destino, tarifa_base)

def getAllViajes()->list[Viaje]:
    viajes = []
    with open(VIAJES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            viajes.append(getViajeFromString(line))

    return viajes

def displayMenuViajes():
    os.system("cls")
    print(Fore.YELLOW + Style.BRIGHT + "RutaSur Transportes | Viajes" + Style.RESET_ALL)
    print(Fore.CYAN + "1. " + Fore.WHITE + "Registrar viaje")
    print(Fore.CYAN + "2. " + Fore.WHITE + "Buscar viaje")
    print(Fore.CYAN + "3. " + Fore.WHITE + "Lista de viajes")
    print(Fore.CYAN + "4. " + Fore.WHITE + "Volver")
    print()

    opcion = input(Fore.WHITE + "Seleccione una opción: ")

    if opcion == "1":
        id_bus = getNonEmptyInteger(Fore.WHITE + "Ingrese el ID del bus: ")
        bus = buscarBusById(id_bus)
        if bus is None:
            print(Fore.RED + "Ese bus no existe.")
        else:
            fechaString = getNonEmptyValue(Fore.WHITE + "Ingrese la fecha (formato AAAA-MM-DD): ")

            try:
                fecha = date.fromisoformat(fechaString)

                horaString = getNonEmptyValue(Fore.WHITE + "Ingrese la hora (formato HH:MM): ")
                try:
                    hora = time.fromisoformat(horaString)

                    id_origen = getNonEmptyInteger(Fore.WHITE + "Ingrese el ID de la ciudad de origen: ")
                    if id_origen != 0 and id_origen != (len(CIUDADES) - 1):
                        print(Fore.RED + "Ciudad no valida. Solo se pueden ingresar viajes Concepción-Santiago o Santiago-Concepción.")
                    else:
                        id_destino = getNonEmptyInteger(Fore.WHITE + "Ingrese el ID de la ciudad de destino: ")
                        if id_destino != 0 and id_destino != (len(CIUDADES) - 1) and id_destino != id_origen:
                            print(Fore.RED + "Ciudad no valida. Solo se pueden ingresar viajes Concepción-Santiago o Santiago-Concepción.")
                        else:
                            tarifa_base = getNonEmptyInteger(Fore.WHITE + "Ingrese la tarifa base: ")
                            if tarifa_base <= 0:
                                print(Fore.RED + "La tarifa base debe ser mayor a 0.")
                            else:
                                registrarViaje(bus, fecha, hora, CIUDADES[id_origen], CIUDADES[id_destino], tarifa_base)
                                print(Fore.GREEN + "Viaje registrado.")
                except ValueError:
                    print(Fore.RED + "Formato de hora invalido.")
            except ValueError:
                print(Fore.RED + "Formato de fecha invalido.")

        continuePrompt()
        displayMenuViajes()
    elif opcion == "2":
        id = getNonEmptyInteger(Fore.WHITE + "Ingrese la ID del bus para buscar: ")
        bus = buscarBusById(id)
        if bus is None:
            print(Fore.RED + "Ese bus no se ha encontrado.")
        else:
            viaje = buscarViaje(bus)
            if viaje is None:
                print(Fore.RED + "Este bus no tiene viajes.")
            else:
                print(viaje.getViajeInfo())

        continuePrompt()
        displayMenuViajes()
    elif opcion == "3":
        for viajes in getAllViajes():
            print(viajes.getViajeInfo())
            print()

        continuePrompt()
        displayMenuViajes()
    elif opcion == "4":
        displayMenuPrincipal()
createFile(CLIENTES_FILE)
createFile(BUSES_FILE)
createFile(VIAJES_FILE)

displayMenuPrincipal()
