Markdown
# Actividad Final Corte #1 - Programación Orientada a Objetos

Este proyecto es un ejercicio de profundización sobre los fundamentos de Python y la POO, aplicado a una analogía de **Gestión de Biblioteca Digital**. 

##  Analogía Elegida
Se ha modelado un sistema donde un **Libro Digital** integra características de múltiples fuentes:
1.  **LibroBase (Abstracción):** Define la estructura obligatoria de cualquier libro.
2.  **RegistroPrestamo (Módulo):** Gestiona los días permitidos para el préstamo.
3.  **UbicacionBiblioteca (Módulo):** Indica el estante o sección física/digital.

##  Requisitos Implementados
* **Clases Abstractas:** Uso del módulo `abc` para definir métodos obligatorios (`__str__` y `mostrar_info`).
* **Herencia Múltiple:** La clase `LibroDigital` hereda de tres clases distintas simultáneamente.
* **Encapsulamiento Robusto:** Atributo protegido `_paginas` gestionado con decoradores `@property` y `@setter`.
* **Validación Lógica:** El sistema incluye una lógica que detecta números negativos en el conteo de páginas y los resuelve automáticamente convirtiéndolos a su valor absoluto (positivo) mediante `abs()`.
* **Polimorfismo:** Demostración de métodos heredados ejecutados en una lista de objetos distintos.

##  Estructura del Proyecto
- `libro_base.py`: Contiene la clase abstracta base.
- `extras.py`: Contiene las clases de apoyo para préstamos y ubicación.
- `main.py`: Clase final, lógica de validación e instanciación de objetos.

##  Instrucciones de Ejecución
Asegúrese de tener todos los archivos en la misma carpeta y ejecute el archivo principal:

```bash
python main.py