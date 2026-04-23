from abc import ABC, abstractmethod

# Clase abstracta Persona
class Persona(ABC):
    def __init__(self, nombre, documento):
        self.nombre = nombre
        self.documento = documento
        
    @abstractmethod
    def mostrar_rol(self):
        pass

# Clase Veterinario (hereda de Persona)
class Veterinario(Persona):
    def __init__(self, nombre, documento, especialidad):
        super().__init__(nombre, documento)
        self.especialidad = especialidad
        
    def mostrar_rol(self):
        return 'hola soy un veterinaro'
    def mostrar_info_veterinario(self):
        info = f'mi info es\nNOMBRE: {self.nombre} \nDOCUMENTO: {self.documento}\nESPECIALIDAD: {self.especialidad}'
        return info
    
    def atender_mascota(self, mascota):
        return f"El veterinario {self.nombre} está atendiendo a la mascota {mascota.nombre}."

# Clase Recepcionista (hereda de Persona)
class Recepcionista(Persona): #cada vez que heredamos
    def __init__(self, nombre, documento):
        super().__init__(nombre, documento)
        self.lista_clientes = []
    
    def mostrar_rol(self):
        return 'hola soy recepcionista'
    def registrar_cliente(self,cliente):
        self.lista_clientes.append(cliente)
        return f"Cliente {cliente.nombre} registrado exitosamente."

# Clase Cliente (hereda de Persona) - Agregacion con Mascota
class Cliente(Persona):
    def __init__(self, nombre, documento, telefono):
        super().__init__(nombre, documento)
        self.telefono = telefono
        self.mascotas = []  # Lista de mascotas (agregacion)
    
    def mostrar_rol(self):
        return "Soy un cliente."
    
    def agregar_mascota(self, mascota):
        self.mascotas.append(mascota)
        return f"mascota {mascota.nombre} agregada al cliente {self.nombre}."
    
    def mostrar_mascotas(self):
        if not self.mascotas:
            return "No tiene mascotas registradas."
        result = ""
        for mascota in self.mascotas:
            result += mascota.mostrar_info() + "\n"
        return result

# Clase Mascota
class Mascota:
    def __init__(self, nombre, especie, edad, peso):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad
        self.peso = peso
    
    def mostrar_info(self):
        return f"Mascota: {self.nombre}, Especie: {self.especie}, Edad: {self.edad} años, Peso: {self.peso} kg."

# Clase Tratamiento
class Tratamiento:
    def __init__(self, nombre, costo, duracion_dias):
        self.nombre = nombre
        self.costo = costo
        self.duracion_dias = duracion_dias
    
    def mostrar_tratamiento(self):
        return f"Tratamiento: {self.nombre}, Costo: ${self.costo}, Duración: {self.duracion_dias} días."

# Clase Consulta (Asociacino con Veterinario y Mascota, Composicion con Tratamiento)
class Consulta:
    def __init__(self, mascota, veterinario, motivo):
        self.mascota = mascota
        self.veterinario = veterinario
        self.motivo = motivo
        self.diagnostico = ""
        self.tratamientos = []  # Lista de tratamientos (composicion)
    
    def crear_tratamiento(self, nombre, costo, duracion_dias):
        tratamiento = Tratamiento(nombre, costo, duracion_dias)
        self.tratamientos.append(tratamiento)
        return f"Tratamiento '{nombre}' creado para la consulta."
    
    def mostrar_resumen(self):
        tratamientos_info = ""
        first = True
        for t in self.tratamientos:
            if not first:
                tratamientos_info += "\n"
            tratamientos_info += t.mostrar_tratamiento()
            first = False
        if not tratamientos_info:
            tratamientos_info = "sin tratamientos."
        return f"Consulta para {self.mascota.nombre} ({self.mascota.especie}) atendida por {self.veterinario.nombre}.\nMotivo: {self.motivo}\nDiagnóstico: {self.diagnostico}\nTratamientos:\n{tratamientos_info}"
    
    def calcular_costo_consulta(self):
        total = 0
        for t in self.tratamientos:
            total += t.costo
        return total

# Clase abstracta MetodoPago
class MetodoPago(ABC):
    @abstractmethod
    def procesar_pago(self, monto):
        pass

# Clases de pago (Polimorfismo)
class PagoEfectivo(MetodoPago):
    def procesar_pago(self, monto):
        return f"Pago en efectivo procesado por ${monto}."

class PagoTarjeta(MetodoPago):
    def procesar_pago(self, monto):
        return f"Pago con tarjeta procesado por ${monto}."

class PagoTransferencia(MetodoPago):
    def procesar_pago(self, monto):
        return f"Pago por transferencia procesado por ${monto}."

# Clase Factura (Usa polimorfismo con MetodoPago)
class Factura:
    def __init__(self, consulta, impuesto=0.19):  # Impuesto del 19%
        self.consulta = consulta
        self.subtotal = consulta.calcular_costo_consulta()
        self.impuesto = impuesto
        self.total = self.calcular_total()
    
    def calcular_total(self):
        return self.subtotal * (1 + self.impuesto)
    
    def pagar(self, metodo_pago):
        return metodo_pago.procesar_pago(self.total)

# Ejemplo de uso para probar el sistema
if __name__ == "__main__":
    # Crear instancias
    vet = Veterinario("Dr. Juan", "123456", "Cirugía")
    recep = Recepcionista("Ana", "789012")
    cliente = Cliente("Carlos", "345678", "555-1234")
    mascota = Mascota("Firulais", "Perro", 3, 15.5)
    mascota2 = Mascota("aslan", "Perro", 2, 20)
    
    # Agregacion Cliente agrega mascota
    cliente.agregar_mascota(mascota)
    cliente.agregar_mascota(mascota2)
    
    # Asociacion  Consulta conecta Veterinario y Mascota
    consulta = Consulta(mascota, vet, "Revisión anual")
    consulta.diagnostico = "Saludable, necesita vacunación."
    consulta.crear_tratamiento("Vacunación", 50, 1)  # Composicion: tratamiento creado dentro de Consulta
    
    # factura y pago (Polimorfismo)
    factura = Factura(consulta)
    pago = PagoTarjeta()
    
    # Mostrar resultados
    print(vet.mostrar_rol())
    print(recep.mostrar_rol())
    print(cliente.mostrar_rol())
    print(recep.registrar_cliente(cliente))
    print(cliente.mostrar_mascotas())
    print(vet.atender_mascota(mascota))
    print(consulta.mostrar_resumen())
    print(f"Costo de consulta: ${consulta.calcular_costo_consulta()}")
    print(f"Total factura: ${factura.total}")
    print(factura.pagar(pago))