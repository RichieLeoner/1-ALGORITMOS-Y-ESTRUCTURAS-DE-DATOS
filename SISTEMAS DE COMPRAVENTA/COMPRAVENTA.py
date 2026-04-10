# ==================================
# SISTEMAS DE COMPRAVENTA
# ==================================
# Hecho Por: Richie Rosario #2014-1648
# Fecha: 07:09 PM AST, Sábado, 19 de Julio de 2025
# ==================================

import sqlite3
from datetime import datetime
import re
from colorama import init, Fore, Style

# Inicializar colorama para compatibilidad con Windows
init()


# ======================
# Funciones de la base de datos
# ======================
def conectar():
    return sqlite3.connect("compraventa.db")


def crear_tablas():
    con = conectar()
    cur = con.cursor()
    try:
        # Dropear tablas existentes para evitar conflictos
        cur.execute("DROP TABLE IF EXISTS factura")
        cur.execute("DROP TABLE IF EXISTS producto")
        cur.execute("DROP TABLE IF EXISTS cliente")

        # Crear tablas
        cur.execute("""
        CREATE TABLE IF NOT EXISTS cliente (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            cedula TEXT,
            telefono TEXT
        )""")
        cur.execute("""
        CREATE TABLE IF NOT EXISTS producto (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            precio REAL NOT NULL,
            vencimiento TEXT
        )""")
        cur.execute("""
        CREATE TABLE IF NOT EXISTS factura (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER,
            producto_id INTEGER,
            fecha TEXT,
            monto REAL,
            FOREIGN KEY (cliente_id) REFERENCES cliente(id),
            FOREIGN KEY (producto_id) REFERENCES producto(id)
        )""")
        con.commit()
        print(f"{Fore.GREEN}Tablas creadas o verificadas con éxito.{Style.RESET_ALL}")
    except sqlite3.Error as e:
        print(f"{Fore.RED}Error al crear tablas: {e}{Style.RESET_ALL}")
    finally:
        con.close()


# ======================
# Validaciones
# ======================
def validar_id(id_str):
    return id_str.isdigit() and int(id_str) > 0


def validar_fecha(fecha):
    pattern = r'^\d{4}-\d{2}-\d{2}$'
    if not re.match(pattern, fecha):
        return False
    try:
        datetime.strptime(fecha, '%Y-%m-%d')
        return True
    except ValueError:
        return False


def validar_precio(precio_str):
    try:
        precio = float(precio_str)
        return precio >= 0
    except ValueError:
        return False


# ======================
# Clientes
# ======================
def agregar_cliente(nombre, cedula, telefono):
    con = conectar()
    cur = con.cursor()
    try:
        cur.execute("INSERT INTO cliente (nombre, cedula, telefono) VALUES (?, ?, ?)",
                    (nombre.strip(), cedula.strip(), telefono.strip()))
        con.commit()
        print(f"{Fore.GREEN}Cliente agregado con éxito.{Style.RESET_ALL}")
    except sqlite3.Error as e:
        print(f"{Fore.RED}Error al agregar cliente: {e}{Style.RESET_ALL}")
    finally:
        con.close()


def ver_clientes():
    con = conectar()
    cur = con.cursor()
    try:
        cur.execute("SELECT * FROM cliente")
        clientes = cur.fetchall()
        if clientes:
            print(f"{Fore.CYAN}Lista de clientes:{Style.RESET_ALL}")
            for cliente in clientes:
                print(f"ID: {cliente[0]}, Nombre: {cliente[1]}, Cédula: {cliente[2]}, Teléfono: {cliente[3]}")
        else:
            print(f"{Fore.YELLOW}No hay clientes registrados.{Style.RESET_ALL}")
    except sqlite3.Error as e:
        print(f"{Fore.RED}Error al consultar clientes: {e}{Style.RESET_ALL}")
    finally:
        con.close()


def eliminar_cliente(cliente_id):
    con = conectar()
    cur = con.cursor()
    try:
        cur.execute("DELETE FROM cliente WHERE id = ?", (cliente_id,))
        con.commit()
        if cur.rowcount > 0:
            print(f"{Fore.GREEN}Cliente eliminado con éxito.{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}Cliente no encontrado.{Style.RESET_ALL}")
    except sqlite3.Error as e:
        print(f"{Fore.RED}Error al eliminar cliente: {e}{Style.RESET_ALL}")
    finally:
        con.close()


def editar_cliente(cliente_id, nuevo_nombre, nueva_cedula, nuevo_telefono):
    con = conectar()
    cur = con.cursor()
    try:
        cur.execute("""
        UPDATE cliente SET nombre = ?, cedula = ?, telefono = ? WHERE id = ?
        """, (nuevo_nombre.strip(), nueva_cedula.strip(), nuevo_telefono.strip(), cliente_id))
        con.commit()
        if cur.rowcount > 0:
            print(f"{Fore.GREEN}Cliente actualizado con éxito.{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}Cliente no encontrado.{Style.RESET_ALL}")
    except sqlite3.Error as e:
        print(f"{Fore.RED}Error al actualizar cliente: {e}{Style.RESET_ALL}")
    finally:
        con.close()


# ======================
# Productos
# ======================
def agregar_producto(nombre, precio, vencimiento):
    if not validar_fecha(vencimiento):
        print(f"{Fore.RED}Fecha de vencimiento inválida. Use formato YYYY-MM-DD.{Style.RESET_ALL}")
        return
    if not validar_precio(precio):
        print(f"{Fore.RED}Precio inválido. Debe ser un número positivo.{Style.RESET_ALL}")
        return
    con = conectar()
    cur = con.cursor()
    try:
        cur.execute("INSERT INTO producto (nombre, precio, vencimiento) VALUES (?, ?, ?)",
                    (nombre.strip(), float(precio), vencimiento))
        con.commit()
        print(f"{Fore.GREEN}Producto agregado con éxito.{Style.RESET_ALL}")
    except sqlite3.Error as e:
        print(f"{Fore.RED}Error al agregar producto: {e}{Style.RESET_ALL}")
    finally:
        con.close()


def ver_productos():
    con = conectar()
    cur = con.cursor()
    try:
        cur.execute("SELECT * FROM producto")
        productos = cur.fetchall()
        if productos:
            print(f"{Fore.CYAN}Lista de productos:{Style.RESET_ALL}")
            for producto in productos:
                print(f"ID: {producto[0]}, Nombre: {producto[1]}, Precio: {producto[2]}, Vencimiento: {producto[3]}")
        else:
            print(f"{Fore.YELLOW}No hay productos registrados.{Style.RESET_ALL}")
    except sqlite3.Error as e:
        print(f"{Fore.RED}Error al consultar productos: {e}{Style.RESET_ALL}")
    finally:
        con.close()


def eliminar_producto(producto_id):
    con = conectar()
    cur = con.cursor()
    try:
        cur.execute("DELETE FROM producto WHERE id = ?", (producto_id,))
        con.commit()
        if cur.rowcount > 0:
            print(f"{Fore.GREEN}Producto eliminado con éxito.{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}Producto no encontrado.{Style.RESET_ALL}")
    except sqlite3.Error as e:
        print(f"{Fore.RED}Error al eliminar producto: {e}{Style.RESET_ALL}")
    finally:
        con.close()


def editar_producto(producto_id, nuevo_nombre, nuevo_precio, nueva_fecha):
    if not validar_fecha(nueva_fecha):
        print(f"{Fore.RED}Fecha de vencimiento inválida. Use formato YYYY-MM-DD.{Style.RESET_ALL}")
        return
    if not validar_precio(nuevo_precio):
        print(f"{Fore.RED}Precio inválido. Debe ser un número positivo.{Style.RESET_ALL}")
        return
    con = conectar()
    cur = con.cursor()
    try:
        cur.execute("""
        UPDATE producto SET nombre = ?, precio = ?, vencimiento = ? WHERE id = ?
        """, (nuevo_nombre.strip(), float(nuevo_precio), nueva_fecha, producto_id))
        con.commit()
        if cur.rowcount > 0:
            print(f"{Fore.GREEN}Producto actualizado con éxito.{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}Producto no encontrado.{Style.RESET_ALL}")
    except sqlite3.Error as e:
        print(f"{Fore.RED}Error al actualizar producto: {e}{Style.RESET_ALL}")
    finally:
        con.close()


# ======================
# Factura
# ======================
def crear_factura(cliente_id, producto_id, fecha):
    if not validar_fecha(fecha):
        print(f"{Fore.RED}Fecha de compra inválida. Use formato YYYY-MM-DD.{Style.RESET_ALL}")
        return
    con = conectar()
    cur = con.cursor()
    try:
        cur.execute("SELECT precio FROM producto WHERE id = ?", (producto_id,))
        resultado = cur.fetchone()
        if resultado:
            monto = resultado[0]
            cur.execute("""
            INSERT INTO factura (cliente_id, producto_id, fecha, monto)
            VALUES (?, ?, ?, ?)
            """, (cliente_id, producto_id, fecha, monto))
            con.commit()
            print(f"{Fore.GREEN}Factura creada con éxito.{Style.RESET_ALL}")
        else:
            print(f"{Fore.YELLOW}Producto no encontrado.{Style.RESET_ALL}")
    except sqlite3.Error as e:
        print(f"{Fore.RED}Error al crear factura: {e}{Style.RESET_ALL}")
    finally:
        con.close()


def ver_facturas():
    con = conectar()
    cur = con.cursor()
    try:
        cur.execute("""
        SELECT factura.id, cliente.nombre, producto.nombre, producto.vencimiento, factura.fecha, factura.monto
        FROM factura
        JOIN cliente ON factura.cliente_id = cliente.id
        JOIN producto ON factura.producto_id = producto.id
        """)
        facturas = cur.fetchall()
        if facturas:
            print(f"{Fore.CYAN}Lista de facturas:{Style.RESET_ALL}")
            for factura in facturas:
                print(
                    f"ID: {factura[0]}, Cliente: {factura[1]}, Producto: {factura[2]}, Vencimiento: {factura[3]}, Fecha: {factura[4]}, Monto: {factura[5]}")
        else:
            print(f"{Fore.YELLOW}No hay facturas registradas.{Style.RESET_ALL}")
    except sqlite3.Error as e:
        print(f"{Fore.RED}Error al consultar facturas: {e}{Style.RESET_ALL}")
    finally:
        con.close()


# ======================
# Menú Principal
# ======================
def menu():
    crear_tablas()
    while True:
        print(f"\n{Fore.BLUE}" + "=" * 40)
        print("=== SISTEMA DE COMPRAVENTA ===")
        print(f"Fecha y hora: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} AST")
        print(f"Hecho por: {Fore.GREEN}Richie Rosario #2014-1648{Style.RESET_ALL}")
        print(f"{Fore.BLUE}" + "=" * 40 + "{Style.RESET_ALL}")
        print("1. Clientes")
        print("2. Productos")
        print("3. Facturas")
        print("0. Salir")

        opcion = input(f"{Fore.YELLOW}Seleccione una opción: {Style.RESET_ALL}").strip()

        if opcion == "1":
            submenu_cliente()
        elif opcion == "2":
            submenu_producto()
        elif opcion == "3":
            submenu_factura()
        elif opcion == "0":
            print(f"{Fore.GREEN}Saliendo del sistema. ¡Hasta luego!{Style.RESET_ALL}")
            break
        else:
            print(f"{Fore.RED}Opción no válida. Intente de nuevo.{Style.RESET_ALL}")


def submenu_cliente():
    while True:
        print(f"\n{Fore.CYAN}--- CLIENTES ---{Style.RESET_ALL}")
        print("1. Agregar cliente")
        print("2. Ver todos los clientes")
        print("3. Eliminar")
        print("4. Editar información de un cliente")
        print("0. Volver al menú principal")
        op = input(f"{Fore.YELLOW}Opción: {Style.RESET_ALL}").strip()

        if not op.isdigit():
            print(f"{Fore.RED}Error: La opción debe ser un número (0, 1, 2, 3 o 4).{Style.RESET_ALL}")
            continue

        op = int(op)

        if op == 1:
            nombre = input("Nombre: ").strip()
            cedula = input("Cédula: ").strip()
            tel = input("Teléfono: ").strip()
            if nombre and (not cedula or len(cedula) <= 15) and (not tel or len(tel) <= 15):
                agregar_cliente(nombre, cedula, tel)
            else:
                print(f"{Fore.RED}Datos inválidos. Verifique los campos.{Style.RESET_ALL}")
        elif op == 2:
            ver_clientes()
        elif op == 3:
            idc = input("ID del cliente: ").strip()
            if validar_id(idc):
                eliminar_cliente(int(idc))
            else:
                print(f"{Fore.RED}ID inválido. Debe ser un número positivo.{Style.RESET_ALL}")
        elif op == 4:
            idc = input("ID: ").strip()
            if validar_id(idc):
                nom = input("Nuevo nombre: ").strip()
                ced = input("Nueva cédula: ").strip()
                tel = input("Nuevo teléfono: ").strip()
                if nom and (not ced or len(ced) <= 15) and (not tel or len(tel) <= 15):
                    editar_cliente(int(idc), nom, ced, tel)
                else:
                    print(f"{Fore.RED}Datos inválidos. Verifique los campos.{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}ID inválido.{Style.RESET_ALL}")
        elif op == 0:
            break
        else:
            print(f"{Fore.RED}Opción no válida. Seleccione 0, 1, 2, 3 o 4.{Style.RESET_ALL}")


def submenu_producto():
    while True:
        print(f"\n{Fore.CYAN}--- PRODUCTOS ---{Style.RESET_ALL}")
        print("1. Agregar producto")
        print("2. Ver productos")
        print("3. Eliminar producto")
        print("4. Editar producto")
        print("0. Volver al menú principal")
        op = input(f"{Fore.YELLOW}Opción: {Style.RESET_ALL}").strip()

        if not op.isdigit():
            print(f"{Fore.RED}Error: La opción debe ser un número (0, 1, 2, 3 o 4).{Style.RESET_ALL}")
            continue

        op = int(op)

        if op == 1:
            nombre = input("Nombre: ").strip()
            precio = input("Precio: ").strip()
            vencimiento = input("Fecha de vencimiento (YYYY-MM-DD): ").strip()
            if nombre and validar_precio(precio) and validar_fecha(vencimiento):
                agregar_producto(nombre, float(precio), vencimiento)
            else:
                print(f"{Fore.RED}Datos inválidos.{Style.RESET_ALL}")
        elif op == 2:
            ver_productos()
        elif op == 3:
            idp = input("ID del producto: ").strip()
            if validar_id(idp):
                eliminar_producto(int(idp))
            else:
                print(f"{Fore.RED}ID inválido.{Style.RESET_ALL}")
        elif op == 4:
            idp = input("ID: ").strip()
            if validar_id(idp):
                nom = input("Nuevo nombre: ").strip()
                pre = input("Nuevo precio: ").strip()
                fec = input("Nueva fecha de vencimiento (YYYY-MM-DD): ").strip()
                if nom and validar_precio(pre) and validar_fecha(fec):
                    editar_producto(int(idp), nom, float(pre), fec)
                else:
                    print(f"{Fore.RED}Datos inválidos.{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}ID inválido.{Style.RESET_ALL}")
        elif op == 0:
            break
        else:
            print(f"{Fore.RED}Opción no válida. Seleccione 0, 1, 2, 3 o 4.{Style.RESET_ALL}")


def submenu_factura():
    while True:
        print(f"\n{Fore.CYAN}--- FACTURAS ---{Style.RESET_ALL}")
        print("1. Crear factura")
        print("2. Ver facturas")
        print("0. Volver al menú principal")
        op = input(f"{Fore.YELLOW}Opción: {Style.RESET_ALL}").strip()

        if not op.isdigit():
            print(f"{Fore.RED}Error: La opción debe ser un número (0, 1 o 2).{Style.RESET_ALL}")
            continue

        op = int(op)

        if op == 1:
            cliente_id = input("ID del cliente: ").strip()
            if not validar_id(cliente_id):
                print(f"{Fore.RED}Error: ID del cliente debe ser un número positivo.{Style.RESET_ALL}")
                continue

            producto_id = input("ID del producto: ").strip()
            if not validar_id(producto_id):
                print(f"{Fore.RED}Error: ID del producto debe ser un número positivo.{Style.RESET_ALL}")
                continue

            fecha = input("Fecha de compra (YYYY-MM-DD): ").strip()
            if not validar_fecha(fecha):
                print(f"{Fore.RED}Error: Fecha inválida. Use el formato YYYY-MM-DD (ej. 2025-07-19).{Style.RESET_ALL}")
                continue

            crear_factura(int(cliente_id), int(producto_id), fecha)
        elif op == 2:
            ver_facturas()
        elif op == 0:
            break
        else:
            print(f"{Fore.RED}Opción no válida. Seleccione 0, 1 o 2.{Style.RESET_ALL}")


# Ejecutar menú
if __name__ == "__main__":
    menu()