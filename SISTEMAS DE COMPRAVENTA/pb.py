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

# Inicializar colorama
init(autoreset=True)


# ======================
# Conexión y Base de Datos
# ======================
def conectar():
    return sqlite3.connect("compraventa.db")


def crear_tablas():
    with conectar() as con:
        cur = con.cursor()
        cur.executescript("""
        DROP TABLE IF EXISTS factura;
        DROP TABLE IF EXISTS producto;
        DROP TABLE IF EXISTS cliente;

        CREATE TABLE cliente (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            cedula TEXT,
            telefono TEXT
        );

        CREATE TABLE producto (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            precio REAL NOT NULL,
            vencimiento TEXT
        );

        CREATE TABLE factura (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER,
            producto_id INTEGER,
            fecha TEXT,
            monto REAL,
            FOREIGN KEY (cliente_id) REFERENCES cliente(id),
            FOREIGN KEY (producto_id) REFERENCES producto(id)
        );

        """)
        print(f"{Fore.GREEN}Tablas creadas con éxito.")


# ======================
# Validaciones
# ======================
def validar_id(id_str):
    return id_str.isdigit() and int(id_str) > 0


def validar_fecha(fecha):
    try:
        datetime.strptime(fecha, '%Y-%m-%d')
        return True
    except ValueError:
        return False


def validar_precio(precio):
    try:
        return float(precio) >= 0
    except ValueError:
        return False


# ======================
# Cliente
# ======================
def agregar_cliente(nombre, cedula, telefono):
    with conectar() as con:
        con.execute("INSERT INTO cliente (nombre, cedula, telefono) VALUES (?, ?, ?)",
                    (nombre.strip(), cedula.strip(), telefono.strip()))
        print(f"{Fore.GREEN}Cliente agregado.")


def ver_clientes():
    with conectar() as con:
        clientes = con.execute("SELECT * FROM cliente").fetchall()
        if clientes:
            print(f"{Fore.CYAN}Clientes registrados:")
            for c in clientes:
                print(f"ID: {c[0]}, Nombre: {c[1]}, Cédula: {c[2]}, Teléfono: {c[3]}")
        else:
            print(f"{Fore.YELLOW}No hay clientes.")


def eliminar_cliente(cliente_id):
    with conectar() as con:
        cur = con.execute("DELETE FROM cliente WHERE id = ?", (cliente_id,))
        print(
            f"{Fore.GREEN if cur.rowcount else Fore.YELLOW}Cliente {'eliminado' if cur.rowcount else 'no encontrado'}.")


def editar_cliente(cliente_id, nombre, cedula, telefono):
    with conectar() as con:
        cur = con.execute("""
            UPDATE cliente SET nombre = ?, cedula = ?, telefono = ? WHERE id = ?
        """, (nombre.strip(), cedula.strip(), telefono.strip(), cliente_id))
        print(
            f"{Fore.GREEN if cur.rowcount else Fore.YELLOW}Cliente {'actualizado' if cur.rowcount else 'no encontrado'}.")


# ======================
# Producto
# ======================
def agregar_producto(nombre, precio, vencimiento):
    if not validar_fecha(vencimiento):
        print(f"{Fore.RED}Fecha no válida (YYYY-MM-DD).")
        return
    if not validar_precio(precio):
        print(f"{Fore.RED}Precio no válido.")
        return
    with conectar() as con:
        con.execute("INSERT INTO producto (nombre, precio, vencimiento) VALUES (?, ?, ?)",
                    (nombre.strip(), float(precio), vencimiento))
        print(f"{Fore.GREEN}Producto agregado.")


def ver_productos():
    with conectar() as con:
        productos = con.execute("SELECT * FROM producto").fetchall()
        if productos:
            print(f"{Fore.CYAN}Productos registrados:")
            for p in productos:
                print(f"ID: {p[0]}, Nombre: {p[1]}, Precio: {p[2]}, Vencimiento: {p[3]}")
        else:
            print(f"{Fore.YELLOW}No hay productos.")


def eliminar_producto(producto_id):
    with conectar() as con:
        cur = con.execute("DELETE FROM producto WHERE id = ?", (producto_id,))
        print(
            f"{Fore.GREEN if cur.rowcount else Fore.YELLOW}Producto {'eliminado' if cur.rowcount else 'no encontrado'}.")


def editar_producto(producto_id, nombre, precio, vencimiento):
    if not validar_fecha(vencimiento) or not validar_precio(precio):
        print(f"{Fore.RED}Datos inválidos.")
        return
    with conectar() as con:
        cur = con.execute("""
            UPDATE producto SET nombre = ?, precio = ?, vencimiento = ? WHERE id = ?
        """, (nombre.strip(), float(precio), vencimiento, producto_id))
        print(
            f"{Fore.GREEN if cur.rowcount else Fore.YELLOW}Producto {'actualizado' if cur.rowcount else 'no encontrado'}.")


# ======================
# Factura
# ======================
def crear_factura(cliente_id, producto_id, fecha):
    if not validar_fecha(fecha):
        print(f"{Fore.RED}Fecha no válida.")
        return
    with conectar() as con:
        producto = con.execute("SELECT precio FROM producto WHERE id = ?", (producto_id,)).fetchone()
        if producto:
            monto = producto[0]
            con.execute("INSERT INTO factura (cliente_id, producto_id, fecha, monto) VALUES (?, ?, ?, ?)",
                        (cliente_id, producto_id, fecha, monto))
            print(f"{Fore.GREEN}Factura creada.")
        else:
            print(f"{Fore.YELLOW}Producto no encontrado.")


def ver_facturas():
    with conectar() as con:
        facturas = con.execute("""
            SELECT factura.id, cliente.nombre, producto.nombre, producto.vencimiento, factura.fecha, factura.monto
            FROM factura
            JOIN cliente ON factura.cliente_id = cliente.id
            JOIN producto ON factura.producto_id = producto.id
        """).fetchall()
        if facturas:
            print(f"{Fore.CYAN}Facturas registradas:")
            for f in facturas:
                print(
                    f"ID: {f[0]}, Cliente: {f[1]}, Producto: {f[2]}, Vencimiento: {f[3]}, Fecha: {f[4]}, Monto: {f[5]}")
        else:
            print(f"{Fore.YELLOW}No hay facturas.")


# ======================
# Menú Principal
# ======================
def menu():
    crear_tablas()
    opciones = {
        "1": submenu_cliente,
        "2": submenu_producto,
        "3": submenu_factura,
        "0": lambda: print(f"{Fore.GREEN}Saliendo del sistema. Hasta luego.")
    }
    while True:
        print(
            f"\n{Fore.BLUE}{'=' * 40}\nSISTEMA DE COMPRAVENTA\nFecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} AST\nHecho por: Richie Rosario\n{'=' * 40}")
        print("1. Clientes\n2. Productos\n3. Facturas\n0. Salir")
        op = input(f"{Fore.YELLOW}Elija una opción: ").strip()
        if op in opciones:
            if op == "0":
                opciones[op]()
                break
            opciones[op]()
        else:
            print(f"{Fore.RED}Opcion invalida.")


def submenu_cliente():
    while True:
        print(f"\n{Fore.CYAN}--- GESTIÓN DE CLIENTES ---")
        print("1. Agregar\n2. Ver\n3. Eliminar\n4. Editar\n0. Volver")
        op = input("Opcion: ").strip()
        if op == "1":
            agregar_cliente(input("Nombre: "), input("Cédula: "), input("Teléfono: "))
        elif op == "2":
            ver_clientes()
        elif op == "3":
            idc = input("ID: ")
            if validar_id(idc): eliminar_cliente(int(idc))
        elif op == "4":
            idc = input("ID: ")
            if validar_id(idc):
                editar_cliente(int(idc), input("Nombre: "), input("Cédula: "), input("Teléfono: "))
        elif op == "0":
            break
        else:
            print(f"{Fore.RED}Opción inválida.")


def submenu_producto():
    while True:
        print(f"\n{Fore.CYAN}--- GESTIÓN DE PRODUCTOS ---")
        print("1. Agregar\n2. Ver\n3. Eliminar\n4. Editar\n0. Volver")
        op = input("Opcion: ").strip()
        if op == "1":
            agregar_producto(input("Nombre: "), input("Precio: "), input("Vencimiento (YYYY-MM-DD): "))
        elif op == "2":
            ver_productos()
        elif op == "3":
            idp = input("ID: ")
            if validar_id(idp): eliminar_producto(int(idp))
        elif op == "4":
            idp = input("ID: ")
            if validar_id(idp):
                editar_producto(int(idp), input("Nombre: "), input("Precio: "), input("Vencimiento (YYYY-MM-DD): "))
        elif op == "0":
            break
        else:
            print(f"{Fore.RED}Opción inválida.")


def submenu_factura():
    while True:
        print(f"\n{Fore.CYAN}--- GESTIÓN DE FACTURAS ---")
        print("1. Crear\n2. Ver\n0. Volver")
        op = input("Opcion: ").strip()
        if op == "1":
            cid = input("ID Cliente: ")
            pid = input("ID Producto: ")
            fecha = input("Fecha (YYYY-MM-DD): ")
            if validar_id(cid) and validar_id(pid) and validar_fecha(fecha):
                crear_factura(int(cid), int(pid), fecha)
        elif op == "2":
            ver_facturas()
        elif op == "0":
            break
        else:
            print(f"{Fore.RED}Opción inválida.")


if __name__ == "__main__":
    menu()
