import re

class DispositivoRed:
    def __init__(self, nombre, ip):
        self.nombre = nombre
        self.ip = ip

    def validar_ip(self):
        # Expresión regular para validar IPv4
        patron = re.compile(r"^(25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)"
                            r"(\.(25[0-5]|2[0-4]\d|1\d{2}|[1-9]?\d)){3}$")
        if patron.match(self.ip):
            print(f"La dirección IP '{self.ip}' del dispositivo '{self.nombre}' es VÁLIDA.")
        else:
            print(f"La dirección IP '{self.ip}' del dispositivo '{self.nombre}' NO es válida.")

# Solicitar datos al usuario
nombre = input("Ingrese el nombre del dispositivo: ")
ip = input("Ingrese la dirección IP: ")

# Crear objeto y validar
dispositivo = DispositivoRed(nombre, ip)
dispositivo.validar_ip()
