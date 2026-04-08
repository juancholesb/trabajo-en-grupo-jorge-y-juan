from libro_base import LibroBase
from extras import RegistroPrestamo, UbicacionBiblioteca

class LibroDigital(LibroBase, RegistroPrestamo, UbicacionBiblioteca):
    def __init__(self, titulo, autor, dias, estante, paginas):
        LibroBase.__init__(self, titulo, autor)
        RegistroPrestamo.__init__(self, dias)
        UbicacionBiblioteca.__init__(self, estante)
        self._paginas = 0
        self.paginas = paginas

    def __str__(self):
        return f"{self.titulo} - {self.autor}"

    def mostrar_info(self):
        return f"Libro con {self._paginas} páginas."

    @property
    def paginas(self):
        return self._paginas

    @paginas.setter
    def paginas(self, valor):
        
        if valor < 0:
            self._paginas = abs(valor)
            print(f"Nota: Se corrigió {valor} a positivo: {self._paginas}")
        else:
            self._paginas = valor

if __name__ == "__main__":
    
    l1 = LibroDigital("Cien años de soledad", "Gabo", 15, "A1", 496)
    l2 = LibroDigital("Don Quijote", "Cervantes", 30, "B4", 800)

    print(" PRUEBA DE SISTEMA ")
    print(l1)
    print(l1.mostrar_info())
    print("-" * 20)

    print(" PRUEBA DE ENCAPSULAMIENTO ")
    print(f"Valor actual: {l1.paginas} páginas")
    
    
    l1.paginas = -250
    print(f"Valor tras corrección: {l1.paginas} páginas")