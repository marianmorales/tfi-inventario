Sistema de Gestión de Inventario

Descripción

Este proyecto fue desarrollado en Python como Trabajo Final Integrador.

La aplicación permite gestionar un inventario de productos utilizando una base de datos SQLite. A través de un menú interactivo en la terminal, el usuario puede registrar, consultar, actualizar, buscar y eliminar productos, además de generar reportes de stock bajo.

Funcionalidades

-Registrar nuevos productos.

-Visualizar todos los productos almacenados.

-Buscar productos mediante su ID.

-Actualizar datos de un producto mediante su ID.

-Eliminar productos mediante su ID.

-Generar un reporte de productos con stock bajo según un límite definido por el usuario.

-Validación de datos ingresados.

-Manejo de errores mediante try-except.

-Consultas parametrizadas para evitar inyecciones SQL.


Estructura de la Base de Datos

Base de datos: inventario.db

Tabla: productos

Campos:

Campo	Tipo
id	INTEGER PRIMARY KEY AUTOINCREMENT

nombre	TEXT NOT NULL

descripcion	TEXT

cantidad	INTEGER NOT NULL

precio	REAL NOT NULL

categoria	TEXT


Tecnologías Utilizadas

-Python 3

-SQLite3

-Colorama (opcional)


Cómo ejecutar el proyecto

-Abrir el proyecto en Visual Studio Code.

-Abrir una terminal.

-Ejecutar: python inventario.py

-Seleccionar una opción del menú.


Menú principal

1. Registrar producto
   
2. Mostrar productos
   
3. Buscar producto por ID
   
4. Actualizar producto
   
5. Eliminar producto
    
6. Reporte de stock bajo
    
7. Salir

Autor

Mariana Morales

Trabajo Final Integrador 
