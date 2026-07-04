# Memoria Técnica

## Sistema de Gestión de Producción Química

**Autor:** Desiderio Hitos Padial

**Asignatura:** Fundamentos de Programación

**Universidad:** UTAMED

**Convocatoria:** Evaluación Continua Extraordinaria 2025-2026

**Lenguaje:** Python 3

---

# 1. Introducción

Este proyecto consiste en el desarrollo de una aplicación de línea de comandos (CLI) para la gestión de una línea de producción química.

La aplicación permite controlar el inventario de materias primas y productos terminados, gestionar órdenes de fabricación, registrar el consumo de materiales, mantener la trazabilidad mediante lotes y almacenar el historial de movimientos realizados durante la producción.

Toda la información se almacena utilizando estructuras de datos en memoria, organizadas mediante un diccionario maestro que centraliza el estado completo del sistema.

El proyecto se ha desarrollado siguiendo una arquitectura modular, separando cada responsabilidad en diferentes módulos para facilitar su mantenimiento, reutilización y comprensión.


# 2. Objetivos

Los objetivos principales del proyecto son:

- Desarrollar una aplicación CLI en Python.
- Gestionar el inventario de materias primas y productos finales.
- Importar datos desde archivos CSV y JSON.
- Crear y administrar órdenes de producción.
- Controlar el consumo de materias primas.
- Registrar automáticamente todos los movimientos del sistema.
- Mantener la trazabilidad mediante lotes de fabricación.
- Exportar el historial de operaciones a un archivo de registro.
- Aplicar una estructura modular utilizando diferentes archivos Python.
- Documentar el código mediante Docstrings y control de versiones con Git.


# 3. Arquitectura del sistema

La aplicación se ha diseñado siguiendo una arquitectura modular, donde cada módulo tiene una responsabilidad concreta. Esta organización facilita el mantenimiento del código, mejora su legibilidad y permite ampliar funcionalidades sin modificar el resto del sistema.

La estructura del proyecto es la siguiente:

- **main.py**: contiene el menú principal y coordina el funcionamiento de la aplicación.
- **state.py**: inicializa el estado general del sistema.
- **inventory.py**: gestiona el inventario y la importación de materiales desde archivos CSV.
- **orders.py**: administra las órdenes de producción y su ciclo de vida.
- **production.py**: controla el consumo de materias primas y la generación de lotes.
- **logger.py**: muestra el historial de movimientos y exporta el archivo `operations.log`.
- **utils.py**: reúne funciones auxiliares, como la validación de datos introducidos por el usuario.

Esta separación permite aplicar el principio de responsabilidad única, haciendo que cada módulo se encargue de una tarea específica.

# 4. Diccionario maestro (state)

Toda la información del sistema se almacena en un único diccionario denominado `state`.

Este diccionario representa el estado completo de la aplicación y contiene las principales estructuras de datos utilizadas durante la ejecución.

Entre ellas destacan:

- `items`: almacena la información descriptiva de cada material o producto.
- `inventory`: registra las cantidades disponibles de cada elemento.
- `orders`: contiene todas las órdenes de producción.
- `lots`: mantiene la trazabilidad de los lotes generados durante la fabricación.
- `movements`: registra todas las entradas y salidas de materiales y productos.

El uso de un único diccionario facilita compartir la información entre los distintos módulos sin necesidad de utilizar variables globales, simplificando el diseño de la aplicación.
