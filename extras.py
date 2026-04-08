class RegistroPrestamo:
    def __init__(self, dias):
        self.dias = dias

    def tiempo_entrega(self):
        return f"Plazo: {self.dias} días"

class UbicacionBiblioteca:
    def __init__(self, estante):
        self.estante = estante

    def donde_esta(self):
        return f"Ubicado en: {self.estante}"

if __name__ == "__main__":
    print("Módulos de apoyo cargados.")