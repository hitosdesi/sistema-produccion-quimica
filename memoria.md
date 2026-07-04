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


# 5. Flujo de funcionamiento

El funcionamiento general de la aplicación sigue la secuencia habitual de un proceso de fabricación industrial.

En primer lugar, el usuario inicializa el sistema e importa el inventario desde un archivo CSV. Posteriormente puede importar órdenes de producción desde un archivo JSON o crear nuevas órdenes manualmente desde la aplicación.

Cuando una orden pasa al estado de producción, es posible registrar el consumo de materias primas. Cada consumo reduce automáticamente el inventario disponible, genera un lote de fabricación y registra un movimiento de salida para mantener la trazabilidad del proceso.

Finalmente, al cerrar la orden de producción, el sistema incrementa el stock del producto terminado, registra un nuevo movimiento de entrada y permite exportar el historial completo de operaciones a un archivo denominado `operations.log`.


# 6. Validaciones implementadas

Durante el desarrollo se implementaron diferentes mecanismos de validación para aumentar la robustez de la aplicación.

Entre las validaciones realizadas destacan:

- Verificación de existencia de archivos CSV y JSON.
- Comprobación de categorías válidas de materiales.
- Control de cantidades negativas.
- Validación de datos numéricos introducidos por el usuario.
- Comprobación de existencia de órdenes de producción.
- Control del cambio correcto entre estados de las órdenes.
- Validación del stock disponible antes de consumir materias primas.


# 7. Decisiones de diseño

Durante el desarrollo del proyecto se tomaron diversas decisiones con el objetivo de conseguir un código claro, modular y fácilmente mantenible.

La aplicación se ha dividido en varios módulos independientes, asignando una única responsabilidad a cada uno de ellos. De esta forma, el mantenimiento y la ampliación del sistema resultan más sencillos.

Toda la información de la aplicación se almacena en un único diccionario maestro (`state`), evitando el uso de variables globales y facilitando el intercambio de información entre módulos.

Además, todas las operaciones importantes generan un registro de movimientos, permitiendo mantener la trazabilidad de los materiales y productos fabricados.

Finalmente, el desarrollo se ha realizado utilizando Git como sistema de control de versiones, realizando commits pequeños y descriptivos para registrar la evolución del proyecto.


# 8. Mejoras futuras

Aunque el proyecto cumple los requisitos solicitados, existen diversas mejoras que podrían implementarse en futuras versiones.

Entre ellas destacan:

- Almacenamiento persistente mediante una base de datos SQLite.
- Interfaz gráfica de usuario (GUI).
- Gestión de usuarios y permisos.
- Generación automática de informes en formato PDF.
- Exportación del inventario y las órdenes a formatos CSV y Excel.
- Sistema de autenticación.
- Gestión de múltiples líneas de producción.
- Incorporación de indicadores de producción y estadísticas.

# 9. Conclusiones

Durante el desarrollo de este proyecto se han aplicado los principales conceptos estudiados en la asignatura de Fundamentos de Programación.

La aplicación desarrollada permite gestionar de forma completa un proceso básico de producción química, incluyendo inventario, órdenes de fabricación, consumo de materias primas, trazabilidad de lotes e historial de movimientos.

Además del desarrollo funcional, el proyecto se ha organizado siguiendo una arquitectura modular, utilizando documentación mediante Docstrings y control de versiones con Git.

Este trabajo ha permitido reforzar conocimientos sobre estructuras de datos, organización del código, validación de información y desarrollo incremental de aplicaciones en Python.
