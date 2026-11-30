# =====================================================
# SISTEMA DE GESTIÓN DE INVENTARIO
# Trabajo Final Integrador
#
# Este programa permite:
# - Registrar productos
# - Mostrar productos
# - Buscar productos por ID
# - Actualizar productos
# - Eliminar productos
# - Generar reportes de stock bajo
#
# Utiliza SQLite para almacenar los datos
# =====================================================

import sqlite3

# -----------------------------------------------------
# Importar colorama para colorear la terminal.
# -----------------------------------------------------
try:
    from colorama import Fore, init
    init(autoreset=True)
except:
    class Fore:
        RED = ""
        GREEN = ""
        BLUE = ""
        CYAN = ""
        YELLOW = ""


# =====================================================
# CREACIÓN DE BASE DE DATOS
# =====================================================

def crear_base_datos():
    """
    Crea la base de datos inventario.db
    y la tabla productos si no existen.
    """

    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    # Crear tabla con los campos requeridos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            categoria TEXT
        )
    """)

    conexion.commit()
    conexion.close()


# =====================================================
# REGISTRAR PRODUCTO
# =====================================================

def registrar_producto():
    """
    Permite registrar un nuevo producto
    en la base de datos.
    """

    print(Fore.CYAN + "\n=== REGISTRAR PRODUCTO ===")

    try:

        # Solicitar nombre
        nombre = input("Nombre: ").strip()

        # Validar nombre obligatorio
        if not nombre:
            print(Fore.RED + "El nombre no puede estar vacío.")
            return

        # Solicitar descripción
        descripcion = input("Descripción: ").strip()

        # Solicitar cantidad
        cantidad = int(input("Cantidad: "))

        # Validar cantidad positiva
        if cantidad < 0:
            print(Fore.RED + "La cantidad no puede ser negativa.")
            return

        # Solicitar precio
        precio = float(input("Precio: "))

        # Validar precio
        if precio <= 0:
            print(Fore.RED + "El precio debe ser mayor que 0.")
            return

        # Solicitar categoría
        categoria = input("Categoría: ").strip()

        # Conectar con la base de datos
        conexion = sqlite3.connect("inventario.db")
        cursor = conexion.cursor()

        # Insertar producto utilizando parámetros
        # para evitar inyecciones SQL
        cursor.execute("""
            INSERT INTO productos
            (nombre, descripcion, cantidad, precio, categoria)
            VALUES (?, ?, ?, ?, ?)
        """, (
            nombre,
            descripcion,
            cantidad,
            precio,
            categoria
        ))

        conexion.commit()
        conexion.close()

        print(Fore.GREEN + "Producto registrado correctamente.")

    except ValueError:
        print(Fore.RED + "Error: ingresá valores válidos.")


# =====================================================
# MOSTRAR PRODUCTOS
# =====================================================

def mostrar_productos():
    """
    Muestra todos los productos almacenados
    en la base de datos.
    """

    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    # Consultar todos los productos
    cursor.execute("SELECT * FROM productos")

    productos = cursor.fetchall()

    conexion.close()

    print(Fore.CYAN + "\n=== LISTA DE PRODUCTOS ===")

    if not productos:
        print(Fore.YELLOW + "No hay productos registrados.")
        return

    # Recorrer e imprimir productos
    for producto in productos:

        print(f"""
ID: {producto[0]}
Nombre: {producto[1]}
Descripción: {producto[2]}
Cantidad: {producto[3]}
Precio: ${producto[4]:.2f}
Categoría: {producto[5]}
---------------------------------------
""")


# =====================================================
# BUSCAR PRODUCTO POR ID
# =====================================================

def buscar_producto():
    """
    Busca un producto mediante su ID.
    """

    try:

        id_producto = int(
            input("\nIngresá el ID del producto: ")
        )

        conexion = sqlite3.connect("inventario.db")
        cursor = conexion.cursor()

        # Buscar por ID
        cursor.execute("""
            SELECT *
            FROM productos
            WHERE id = ?
        """, (id_producto,))

        producto = cursor.fetchone()

        conexion.close()

        if producto:

            print(Fore.GREEN + "\nProducto encontrado")

            print(f"""
ID: {producto[0]}
Nombre: {producto[1]}
Descripción: {producto[2]}
Cantidad: {producto[3]}
Precio: ${producto[4]:.2f}
Categoría: {producto[5]}
""")

        else:
            print(Fore.RED + "No existe un producto con ese ID.")

    except ValueError:
        print(Fore.RED + "El ID debe ser numérico.")


# =====================================================
# ACTUALIZAR PRODUCTO
# =====================================================

def actualizar_producto():
    """
    Actualiza los datos de un producto
    utilizando su ID.
    """

    try:

        id_producto = int(
            input("\nIngresá el ID del producto: ")
        )

        conexion = sqlite3.connect("inventario.db")
        cursor = conexion.cursor()

        # Verificar si el producto existe
        cursor.execute("""
            SELECT *
            FROM productos
            WHERE id = ?
        """, (id_producto,))

        producto = cursor.fetchone()

        if not producto:
            print(Fore.RED + "Producto no encontrado.")
            conexion.close()
            return

        # Solicitar nuevos datos
        nombre = input("Nuevo nombre: ").strip()
        descripcion = input("Nueva descripción: ").strip()
        cantidad = int(input("Nueva cantidad: "))
        precio = float(input("Nuevo precio: "))
        categoria = input("Nueva categoría: ").strip()

        # Actualizar información
        cursor.execute("""
            UPDATE productos
            SET nombre = ?,
                descripcion = ?,
                cantidad = ?,
                precio = ?,
                categoria = ?
            WHERE id = ?
        """, (
            nombre,
            descripcion,
            cantidad,
            precio,
            categoria,
            id_producto
        ))

        conexion.commit()
        conexion.close()

        print(Fore.GREEN + "Producto actualizado correctamente.")

    except ValueError:
        print(Fore.RED + "Datos inválidos.")


# =====================================================
# ELIMINAR PRODUCTO
# =====================================================

def eliminar_producto():
    """
    Elimina un producto utilizando su ID.
    """

    try:

        id_producto = int(
            input("\nIngresá el ID a eliminar: ")
        )

        # Confirmar eliminación
        confirmacion = input(
            "¿Seguro que desea eliminarlo? (S/N): "
        ).upper()

        if confirmacion != "S":
            print(Fore.YELLOW + "Operación cancelada.")
            return

        conexion = sqlite3.connect("inventario.db")
        cursor = conexion.cursor()

        # Eliminar producto
        cursor.execute("""
            DELETE FROM productos
            WHERE id = ?
        """, (id_producto,))

        conexion.commit()
        conexion.close()

        print(Fore.GREEN + "Producto eliminado correctamente.")

    except ValueError:
        print(Fore.RED + "ID inválido.")


# =====================================================
# REPORTE DE STOCK BAJO
# =====================================================

def reporte_stock_bajo():
    """
    Muestra los productos cuya cantidad
    sea menor o igual al límite indicado
    por el usuario.
    """

    try:

        limite = int(
            input(
                "\nMostrar productos con cantidad menor o igual a: "
            )
        )

        conexion = sqlite3.connect("inventario.db")
        cursor = conexion.cursor()

        # Buscar productos con poco stock
        cursor.execute("""
            SELECT *
            FROM productos
            WHERE cantidad <= ?
        """, (limite,))

        productos = cursor.fetchall()

        conexion.close()

        print(
            Fore.CYAN +
            "\n=== REPORTE DE STOCK BAJO ==="
        )

        if not productos:
            print(Fore.YELLOW + "No se encontraron productos.")
            return

        # Mostrar resultados
        for producto in productos:

            print(
                f"ID: {producto[0]} | "
                f"Nombre: {producto[1]} | "
                f"Cantidad: {producto[3]}"
            )

    except ValueError:
        print(Fore.RED + "Ingresá un número válido.")


# =====================================================
# MENÚ PRINCIPAL
# =====================================================

def menu():
    """
    Menú principal del sistema.
    Permite acceder a todas las funciones.
    """

    while True:

        print(Fore.BLUE + """
====================================
     SISTEMA DE INVENTARIO
====================================
1. Registrar producto
2. Mostrar productos
3. Buscar producto por ID
4. Actualizar producto
5. Eliminar producto
6. Reporte de stock bajo
7. Salir
====================================
""")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_producto()

        elif opcion == "2":
            mostrar_productos()

        elif opcion == "3":
            buscar_producto()

        elif opcion == "4":
            actualizar_producto()

        elif opcion == "5":
            eliminar_producto()

        elif opcion == "6":
            reporte_stock_bajo()

        elif opcion == "7":
            print(Fore.GREEN + "Programa finalizado.")
            break

        else:
            print(Fore.RED + "Opción inválida.")


# =====================================================
# PUNTO DE INICIO DEL PROGRAMA
# =====================================================

# Crear la base de datos antes de iniciar
crear_base_datos()

# Ejecutar menú principal
menu()