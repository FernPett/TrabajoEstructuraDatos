from cmath import e
from enum import Enum
from datetime import date, time
import os
from colorama import Back, Fore, Style, just_fix_windows_console

class Nodo:
    def __init__(self, dato) -> None:
        self.dato = dato
        self.siguiente = None

class ListaEnlazada:
    def __init__(self) -> None:
        self.cabeza = None

    def agregar(self, dato) -> None:
        nuevo = Nodo(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente is not None:
                actual = actual.siguiente
            actual.siguiente = nuevo

    def obtener(self, indice:int):
        if indice < 0:
            raise Exception("Indice invalido.")
        actual = self.cabeza
        i = 0
        while actual is not None:
            if i == indice:
                return actual.dato
            actual = actual.siguiente
            i = i + 1
        raise Exception("Indive invalido.")

    def contiene(self, dato) -> bool:
        actual = self.cabeza
        while actual is not None:
            if actual.dato == dato:
                return True
            actual = actual.siguiente
        return False

    def __len__(self) -> int:
        contador = 0
        actual = self.cabeza
        while actual is not None:
            contador = contador + 1
            actual = actual.siguiente
        return contador

    def __getitem__(self, indice:int):
        return self.obtener(indice)

    def __contains__(self, dato) -> bool:
        return self.contiene(dato)

    def __iter__(self):
        actual = self.cabeza
        while actual is not None:
            yield actual.dato
            actual = actual.siguiente

def quickSort(lista:ListaEnlazada, clave=None) -> ListaEnlazada:
    if lista.cabeza is None or lista.cabeza.siguiente is None:
        copia = ListaEnlazada()
        actual = lista.cabeza
        while actual is not None:
            copia.agregar(actual.dato)
            actual = actual.siguiente
        return copia

    pivote = lista.cabeza.dato
    if clave is not None:
        clavePivote = clave(pivote)
    else:
        clavePivote = pivote

    menores = ListaEnlazada()
    iguales = ListaEnlazada()
    mayores = ListaEnlazada()

    actual = lista.cabeza
    while actual is not None:
        valor = clave(actual.dato) if clave is not None else actual.dato
        if valor < clavePivote:
            menores.agregar(actual.dato)
        elif valor > clavePivote:
            mayores.agregar(actual.dato)
        else:
            iguales.agregar(actual.dato)
        actual = actual.siguiente

    menoresOrdenados = quickSort(menores, clave)
    mayoresOrdenados = quickSort(mayores, clave)

    resultado = ListaEnlazada()
    for elem in menoresOrdenados:
        resultado.agregar(elem)
    for elem in iguales:
        resultado.agregar(elem)
    for elem in mayoresOrdenados:
        resultado.agregar(elem)

    return resultado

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

    def __str__(self) -> str:
        return str(self.id_pasaje) + "," + str(self.id_viaje) + "," + str(self.id_cliente) + "," + str(self.id_origen) + "," + str(self.id_destino) + "," + str(self.asiento) + "," + str(self.valor) + "," + str(self.estado.value)


CLIENTES_FILE = "clientes.csv"
BUSES_FILE = "buses.csv"
CIUDADES = ListaEnlazada()
CIUDADES.agregar(Ciudad(0, "Concepción", 0))
CIUDADES.agregar(Ciudad(1, "Chillán", 1))
CIUDADES.agregar(Ciudad(2, "Linares", 2))
CIUDADES.agregar(Ciudad(3, "Talca", 3))
CIUDADES.agregar(Ciudad(4, "Rancagua", 4))
CIUDADES.agregar(Ciudad(5, "Santiago", 5))
VIAJES_FILE = "viajes.csv"
PASAJES_FILE = "pasajes.csv"

just_fix_windows_console()

def displayMenuPrincipal():
    os.system("cls")
    print(Fore.YELLOW + Style.BRIGHT + "RutaSur Transportes" + Style.RESET_ALL)
    print(Fore.CYAN + "1. " + Fore.WHITE + "Clientes")
    print(Fore.CYAN + "2. " + Fore.WHITE + "Buses")
    print(Fore.CYAN + "3. " + Fore.WHITE + "Ciudades")
    print(Fore.CYAN + "4. " + Fore.WHITE + "Viajes")
    print(Fore.CYAN + "5. " + Fore.WHITE + "Pasajes")
    print(Fore.CYAN + "6. " + Fore.WHITE + "Nómina de pasajeros")
    print(Fore.CYAN + "7. " + Fore.WHITE + "Consultas y reportes")
    print(Fore.CYAN + "8. " + Fore.WHITE + "Salir")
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
        displayMenuPasajes()
    elif opcion == "6":
        displayNominaPasajeros()
    elif opcion == "7":
        displayMenuReportes()
    elif opcion == "8":
        return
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

def appendLine(filePath:str, line:str)->None:
    with open(filePath, "r", encoding="utf-8") as file:
        contenido = file.read()

    with open(filePath, "a", encoding="utf-8") as file:
        if len(contenido) > 0 and not contenido.endswith("\n"):
            file.write("\n")
        file.write(line + "\n")

## FUNCIONES DE CLIENTES
def registrarCliente(rut:str, nombres:str, apellido_paterno:str, apellido_materno:str, contacto:str)->None:
    with open(CLIENTES_FILE, "r", encoding="utf-8") as file:
        ultimaLinea = None
        for line in file:
            if line.strip() == "":
                continue
            rutTest = line.strip().split(",")[1].upper()
            if rutTest == rut.upper():
                raise Exception("El RUT ya existe.")

            ultimaLinea = line.strip()

        id = 0
        if ultimaLinea is not None:
            split = ultimaLinea.split(",")
            id = int(split[0]) + 1

    cliente = Cliente(id, rut, nombres, apellido_paterno, apellido_materno, contacto)
    appendLine(CLIENTES_FILE, str(cliente))

def buscarCliente(rut:str)->Cliente | None:
    with open(CLIENTES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip() == "":
                continue
            split = line.strip().split(",")
            rutTest = split[1].upper()
            if rutTest == rut.upper():
                return getClientFromString(line)

    return None

def buscarClienteById(id:int)->Cliente | None:
    with open(CLIENTES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip() == "":
                continue
            split = line.strip().split(",")
            testId = int(split[0])
            if testId == id:
                return getClientFromString(line)

    return None


def getClientFromString(line:str)->Cliente:
    split = line.strip().split(",")
    rutTest = split[1]
    id = split[0]
    nombre = split[2]
    apellidoPaterno = split[3]
    apellidoMaterno = split[4]
    contacto = split[5]

    return Cliente(int(id), rutTest, nombre, apellidoPaterno, apellidoMaterno, contacto)

def getAllClientes()->ListaEnlazada:
    clientes = ListaEnlazada()
    with open(CLIENTES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip() == "":
                continue
            clientes.agregar(getClientFromString(line))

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
            if line.strip() == "":
                continue
            patenteTest = line.strip().split(",")[1].upper()
            if patenteTest == patente.upper():
                raise Exception("La patente ya existe.")

            ultimaLinea = line.strip()

        id = 0
        if ultimaLinea is not None:
            split = ultimaLinea.split(",")
            id = int(split[0]) + 1

    bus = Bus(id, patente, capacidad, estado)
    appendLine(BUSES_FILE, str(bus))

def buscarBus(patente:str)->Bus | None:
    with open(BUSES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip() == "":
                continue
            split = line.strip().split(",")
            patenteTest = split[1].upper()
            if patenteTest == patente.upper():
                return getBusFromString(line)

    return None

def buscarBusById(id:int)->Bus | None:
    with open(BUSES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip() == "":
                continue
            split = line.strip().split(",")
            testId = int(split[0])
            if testId == id:
                return getBusFromString(line)

    return None

def getBusFromString(line:str)->Bus:
    split = line.strip().split(",")
    patenteTest = split[1]
    id = split[0]
    capacidad = int(split[2])
    estado = EstadoBus(int(split[3]))

    return Bus(int(id), patenteTest, capacidad, estado)

def getAllBuses()->ListaEnlazada:
    buses = ListaEnlazada()
    with open(BUSES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip() == "":
                continue
            buses.agregar(getBusFromString(line))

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
            if line.strip() == "":
                continue
            ultimaLinea = line.strip()

        id = 0
        if ultimaLinea is not None:
            split = ultimaLinea.split(",")
            id = int(split[0]) + 1

    viaje = Viaje(id, bus.id_bus, fecha, hora, origen.id_ciudad, destino.id_ciudad, tarifa_base)
    appendLine(VIAJES_FILE, str(viaje))

def buscarViaje(bus:Bus)->Viaje | None:
    with open(VIAJES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip() == "":
                continue
            split = line.strip().split(",")
            busTest = int(split[1])
            if busTest == bus.id_bus:
                return getViajeFromString(line)

    return None

def buscarViajeById(id:int)->Viaje | None:
    with open(VIAJES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip() == "":
                continue
            split = line.strip().split(",")
            testId = int(split[0])
            if testId == id:
                return getViajeFromString(line)

    return None


def getViajeFromString(line:str)->Viaje:
    split = line.strip().split(",")
    busId = int(split[1])
    id = int(split[0])
    fecha = date.fromisoformat(split[2])
    hora = time.fromisoformat(split[3])
    id_origen = int(split[4])
    id_destino = int(split[5])
    tarifa_base = int(split[6])

    return Viaje(id, busId, fecha, hora, id_origen, id_destino, tarifa_base)

def getAllViajes()->ListaEnlazada:
    viajes = ListaEnlazada()
    with open(VIAJES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip() == "":
                continue
            viajes.agregar(getViajeFromString(line))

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

## FUNCIONES DE PASAJES
def registrarPasaje(viaje:Viaje, cliente:Cliente, origen:Ciudad, destino:Ciudad, asiento:int)->None:
    precio = int(viaje.tarifa_base * (abs(origen.posicion - destino.posicion) / 5))
    with open(PASAJES_FILE, "r", encoding="utf-8") as file:
        ultimaLinea = None
        for line in file:
            if line.strip() == "":
                continue
            pasajePosible = getPasajeFromString(line)
            nuevo_inicio = min(origen.posicion, destino.posicion)
            nuevo_fin = max(origen.posicion, destino.posicion)

            existente_inicio = min(pasajePosible.id_origen, pasajePosible.id_destino)
            existente_fin = max(pasajePosible.id_origen, pasajePosible.id_destino)

            if pasajePosible.id_viaje == viaje.id_viaje and pasajePosible.asiento == asiento and pasajePosible.estado == EstadoPasaje.VALIDO and nuevo_inicio < existente_fin and nuevo_fin > existente_inicio:
                raise Exception("El asiento ya esta ocupado.")

            ultimaLinea = line.strip()

        id = 0
        if ultimaLinea is not None:
            split = ultimaLinea.split(",")
            id = int(split[0]) + 1

    pasaje = Pasaje(id, viaje.id_viaje, cliente.id_cliente, origen.id_ciudad, destino.id_ciudad, asiento, precio, EstadoPasaje.VALIDO)
    appendLine(PASAJES_FILE, str(pasaje))

def anularPasaje(id_pasaje:int)->bool:
    pasajes = getAllPasajes()
    encontrado = False
    for pasaje in pasajes:
        if pasaje.id_pasaje == id_pasaje:
            pasaje.estado = EstadoPasaje.ANULADO
            encontrado = True
            break

    if encontrado:
        with open(PASAJES_FILE, "w", encoding="utf-8") as file:
            for pasaje in pasajes:
                file.write(str(pasaje) + "\n")

    return encontrado

def buscarPasajeById(id:int)->Pasaje | None:
    with open(PASAJES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip() == "":
                continue
            split = line.strip().split(",")
            testId = int(split[0])
            if testId == id:
                return getPasajeFromString(line)

    return None

def getPasajeFromString(line:str)->Pasaje:
    split = line.strip().split(",")
    viajeId = int(split[1])
    clienteId = int(split[2])
    id = split[0]
    origenId = int(split[3])
    destinoId = int(split[4])
    asiento = int(split[5])
    precio = int(split[6])
    estado = EstadoPasaje(int(split[7]))

    return Pasaje(int(id), viajeId, clienteId, origenId, destinoId, asiento, precio, estado)

def getAllPasajes()->ListaEnlazada:
    pasajes = ListaEnlazada()
    with open(PASAJES_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if line.strip() == "":
                continue
            pasajes.agregar(getPasajeFromString(line))

    return pasajes

def displayMenuPasajes():
    os.system("cls")
    print(Fore.YELLOW + Style.BRIGHT + "RutaSur Transportes | Pasajes" + Style.RESET_ALL)
    print(Fore.CYAN + "1. " + Fore.WHITE + "Registrar pasaje")
    print(Fore.CYAN + "2. " + Fore.WHITE + "Anular pasaje")
    print(Fore.CYAN + "3. " + Fore.WHITE + "Volver")
    print()

    opcion = input(Fore.WHITE + "Seleccione una opción: ")

    if opcion == "1":
        id_cliente = getNonEmptyInteger(Fore.WHITE + "Ingrese el ID del cliente: ")
        cliente = buscarClienteById(id_cliente)
        if cliente is None:
            print(Fore.RED + "Ese cliente no existe.")
        else:
            id_viaje = getNonEmptyInteger(Fore.WHITE + "Ingrese el ID del viaje: ")
            viaje = buscarViajeById(id_viaje)
            if viaje is None:
                print(Fore.RED + "Ese viaje no existe.")
            else:
                id_origen = getNonEmptyInteger(Fore.WHITE + "Ingrese el ID de la ciudad de origen: ")
                if id_origen < 0 and id_origen > (len(CIUDADES) - 1):
                    print(Fore.RED + "Ciudad no valida.")
                else:
                    id_destino = getNonEmptyInteger(Fore.WHITE + "Ingrese el ID de la ciudad de destino: ")
                    if id_origen < 0 and id_destino > (len(CIUDADES) - 1) and id_destino != id_origen:
                        print(Fore.RED + "Ciudad no valida.")
                    else:
                        sentidoViaje = viaje.id_origen - viaje.id_destino
                        sentidoPasaje = id_origen - id_destino
                        if sentidoViaje * sentidoPasaje <= 0:
                            print(Fore.RED + "El sentido no es correcto.")
                        else:
                            asiento = getNonEmptyInteger(Fore.WHITE + "Ingrese el asiento a comprar: ")
                            bus = buscarBusById(viaje.id_bus)
                            if asiento <= 0 or asiento > bus.capacidad:
                                print(Fore.RED + "El asiento no es valido.")
                            else:
                                try:
                                    registrarPasaje(viaje, cliente, CIUDADES[id_origen], CIUDADES[id_destino], asiento)
                                    print(Fore.GREEN + "El pasaje ha sido registrado.")
                                except Exception as ex:
                                    print(Fore.RED + str(ex))

        continuePrompt()
        displayMenuPasajes()
    elif opcion == "2":
        id = getNonEmptyInteger(Fore.WHITE + "Ingrese el ID del pasaje a anular: ")
        if not anularPasaje(id):
            print(Fore.RED + "Ese pasaje no se ha encontrado.")
        else:
            print(Fore.GREEN + "Pasaje anulado.")

        continuePrompt()
        displayMenuPasajes()
    elif opcion == "3":
        displayMenuPrincipal()

# Funciones de la nomina
def claveApellidoPaterno(item):
    pasaje = item[0]
    cliente = item[1]
    viaje = item[2]
    return (
        cliente.apellido_paterno.lower(),
        cliente.apellido_materno.lower(),
        cliente.nombres.lower(),
        pasaje.asiento,
        abs(pasaje.id_origen - viaje.id_origen)
    )

def claveNombres(item):
    pasaje = item[0]
    cliente = item[1]
    viaje = item[2]
    return (
        cliente.nombres.lower(),
        cliente.apellido_paterno.lower(),
        cliente.apellido_materno.lower(),
        pasaje.asiento,
        abs(pasaje.id_origen - viaje.id_origen)
    )

def claveAsiento(item):
    pasaje = item[0]
    cliente = item[1]
    viaje = item[2]
    return (
        pasaje.asiento,
        abs(pasaje.id_origen - viaje.id_origen),
        cliente.apellido_paterno.lower(),
        cliente.apellido_materno.lower(),
        cliente.nombres.lower()
    )

def obtenerNominaViaje(viaje:Viaje, criterio:str)->ListaEnlazada:
    nomina = ListaEnlazada()
    for pasaje in getAllPasajes():
        if pasaje.id_viaje == viaje.id_viaje and pasaje.estado == EstadoPasaje.VALIDO:
            cliente = buscarClienteById(pasaje.id_cliente)
            nomina.agregar((pasaje, cliente, viaje))

    if criterio == "1":
        return quickSort(nomina, claveApellidoPaterno)
    elif criterio == "2":
        return quickSort(nomina, claveNombres)
    elif criterio == "3":
        return quickSort(nomina, claveAsiento)

    return nomina

def displayNominaPasajeros():
    os.system("cls")
    print(Fore.YELLOW + Style.BRIGHT + "RutaSur Transportes | Nómina de pasajeros" + Style.RESET_ALL)
    id_viaje = getNonEmptyInteger(Fore.WHITE + "Ingrese el ID del viaje: ")
    viaje = buscarViajeById(id_viaje)

    if viaje is None:
        print(Fore.RED + "Ese viaje no existe.")
        continuePrompt()
        displayMenuPrincipal()
        return

    print()
    print(Fore.CYAN + "1. " + Fore.WHITE + "Ordenar por apellido paterno (ascendente)")
    print(Fore.CYAN + "2. " + Fore.WHITE + "Ordenar por nombres (ascendente)")
    print(Fore.CYAN + "3. " + Fore.WHITE + "Ordenar por número de asiento (ascendente)")
    print()

    criterio = input(Fore.WHITE + "Seleccione el criterio: ").strip().lower()
    if criterio != "1" and criterio != "2" and criterio != "3":
        print(Fore.RED + "Criterio no valido.")
        continuePrompt()
        displayMenuPrincipal()
        return

    nomina = obtenerNominaViaje(viaje, criterio)
    print()
    if len(nomina) == 0:
        print(Fore.YELLOW + "Este viaje no tiene pasajes vigentes.")
    else:
        print(Fore.CYAN + "Asiento | Apellido Paterno | Apellido Materno | Nombres | Embarque | Destino" + Style.RESET_ALL)
        for item in nomina:
            pasaje = item[0]
            cliente = item[1]
            embarque = CIUDADES[pasaje.id_origen].nombre
            destino = CIUDADES[pasaje.id_destino].nombre
            print(Fore.WHITE + str(pasaje.asiento) + " | " + cliente.apellido_paterno + " | " + cliente.apellido_materno + " | " + cliente.nombres + " | " + embarque + " | " + destino)

    print()
    continuePrompt()
    displayMenuPrincipal()

## Reportes
def displayMenuReportes():
    os.system("cls")
    print(Fore.YELLOW + Style.BRIGHT + "RutaSur Transportes | Consultas y reportes" + Style.RESET_ALL)
    print(Fore.CYAN + "1. " + Fore.WHITE + "Listado de clientes, buses y viajes programados")
    print(Fore.CYAN + "2. " + Fore.WHITE + "Pasajes vigentes y anulados de un viaje")
    print(Fore.CYAN + "3. " + Fore.WHITE + "Recaudación vigente de un viaje")
    print(Fore.CYAN + "4. " + Fore.WHITE + "Ocupación y disponibilidad de asientos por tramo")
    print(Fore.CYAN + "5. " + Fore.WHITE + "Volver")
    print()

    opcion = input(Fore.WHITE + "Seleccione una opción: ")

    if opcion == "1":
        print(Fore.YELLOW + "--- CLIENTES ---")
        clientes = getAllClientes()
        if len(clientes) == 0:
            print(Fore.WHITE + "No hay clientes registrados.")
        else:
            for cliente in clientes:
                print(cliente.getClientInfo())

        print(Fore.YELLOW + "--- BUSES ---")
        buses = getAllBuses()
        if len(buses) == 0:
            print(Fore.WHITE + "No hay buses registrados.")
        else:
            for bus in buses:
                print(bus.getBusInfo())

        print(Fore.YELLOW + "--- VIAJES PROGRAMADOS ---")
        viajes = getAllViajes()
        if len(viajes) == 0:
            print(Fore.WHITE + "No hay viajes programados.")
        else:
            for viaje in viajes:
                print(viaje.getViajeInfo())

        continuePrompt()
        displayMenuReportes()
    elif opcion == "2":
        id_viaje = getNonEmptyInteger(Fore.WHITE + "Ingrese el ID del viaje: ")
        viaje = buscarViajeById(id_viaje)
        if viaje is None:
            print(Fore.RED + "Ese viaje no existe.")
        else:
            encontrados = 0
            print(Fore.CYAN + "ID | Asiento | Cliente | Embarque | Destino | Valor | Estado" + Style.RESET_ALL)
            for pasaje in getAllPasajes():
                if pasaje.id_viaje == viaje.id_viaje:
                    encontrados = encontrados + 1
                    cliente = buscarClienteById(pasaje.id_cliente)
                    nombreCliente = cliente.nombres + " " + cliente.apellido_paterno if cliente is not None else "ID " + str(pasaje.id_cliente)
                    embarque = CIUDADES[pasaje.id_origen].nombre
                    destino = CIUDADES[pasaje.id_destino].nombre
                    if pasaje.estado == EstadoPasaje.VALIDO:
                        estadoTexto = Fore.GREEN + "VIGENTE" + Style.RESET_ALL
                    else:
                        estadoTexto = Fore.RED + "ANULADO" + Style.RESET_ALL
                    print(Fore.WHITE + str(pasaje.id_pasaje) + " | " + str(pasaje.asiento) + " | " + nombreCliente + " | " + embarque + " | " + destino + " | $" + str(pasaje.valor) + " | " + estadoTexto)

            if encontrados == 0:
                print(Fore.YELLOW + "Este viaje no tiene pasajes registrados.")

        continuePrompt()
        displayMenuReportes()
    elif opcion == "3":
        id_viaje = getNonEmptyInteger(Fore.WHITE + "Ingrese el ID del viaje: ")
        viaje = buscarViajeById(id_viaje)
        if viaje is None:
            print(Fore.RED + "Ese viaje no existe.")
        else:
            recaudacion = 0
            vigentes = 0
            anulados = 0
            for pasaje in getAllPasajes():
                if pasaje.id_viaje == viaje.id_viaje:
                    if pasaje.estado == EstadoPasaje.VALIDO:
                        recaudacion = recaudacion + pasaje.valor
                        vigentes = vigentes + 1
                    else:
                        anulados = anulados + 1

            print(Fore.YELLOW + "Viaje ID: " + str(viaje.id_viaje))
            print(Fore.GREEN + "Pasajes vigentes: " + str(vigentes))
            print(Fore.RED + "Pasajes anulados: " + str(anulados))
            print(Fore.YELLOW + "Recaudación vigente: $" + str(recaudacion))

        continuePrompt()
        displayMenuReportes()
    elif opcion == "4":
        id_viaje = getNonEmptyInteger(Fore.WHITE + "Ingrese el ID del viaje: ")
        viaje = buscarViajeById(id_viaje)
        if viaje is None:
            print(Fore.RED + "Ese viaje no existe.")
        else:
            id_origen = getNonEmptyInteger(Fore.WHITE + "Ingrese el ID de la ciudad de origen del tramo: ")
            id_destino = getNonEmptyInteger(Fore.WHITE + "Ingrese el ID de la ciudad de destino del tramo: ")

            if id_origen < 0 or id_origen >= len(CIUDADES) or id_destino < 0 or id_destino >= len(CIUDADES) or id_origen == id_destino:
                print(Fore.RED + "Ciudad no valida.")
            else:
                sentidoViaje = viaje.id_origen - viaje.id_destino
                sentidoTramo = id_origen - id_destino
                if sentidoViaje * sentidoTramo <= 0:
                    print(Fore.RED + "El sentido del tramo no corresponde al viaje.")
                else:
                    bus = buscarBusById(viaje.id_bus)
                    tramo_inicio = min(id_origen, id_destino)
                    tramo_fin = max(id_origen, id_destino)

                    ocupados = ListaEnlazada()
                    for pasaje in getAllPasajes():
                        if pasaje.id_viaje == viaje.id_viaje and pasaje.estado == EstadoPasaje.VALIDO:
                            p_inicio = min(pasaje.id_origen, pasaje.id_destino)
                            p_fin = max(pasaje.id_origen, pasaje.id_destino)
                            if tramo_inicio < p_fin and tramo_fin > p_inicio:
                                if not ocupados.contiene(pasaje.asiento):
                                    ocupados.agregar(pasaje.asiento)

                    ocupados = quickSort(ocupados)
                    disponibles = ListaEnlazada()
                    for asiento in range(1, bus.capacidad + 1):
                        if not ocupados.contiene(asiento):
                            disponibles.agregar(asiento)

                    print(Fore.YELLOW + "Tramo: " + CIUDADES[id_origen].nombre + " - " + CIUDADES[id_destino].nombre)
                    print(Fore.WHITE + "Capacidad del bus: " + str(bus.capacidad))
                    print(Fore.RED + "Ocupados (" + str(len(ocupados)) + "): " + str(ocupados))
                    print(Fore.GREEN + "Disponibles (" + str(len(disponibles)) + "): " + str(disponibles))

        continuePrompt()
        displayMenuReportes()
    elif opcion == "5":
        displayMenuPrincipal()
    else:
        displayMenuReportes()

createFile(CLIENTES_FILE)
createFile(BUSES_FILE)
createFile(VIAJES_FILE)
createFile(PASAJES_FILE)

displayMenuPrincipal()
