from abc import ABC, abstractmethod

class LibroBase(ABC):
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor

    @abstractmethod
    def __str__(self):
        pass

    @abstractmethod
    def mostrar_info(self):
        pass

if __name__ == "__main__":
    print("Módulo de abstracción cargado.")