import sqlite3

def conectar():
    return sqlite3.connect("compraventa.db")

def crear_tablas():
    con = conectar()
    cur = con.cursor()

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
    con.close()

# CLIENTES
def agregar_cliente(nombre, cedula, telefono):
    con = conectar()
    cur = con.cursor()
    cur.execute("INSERT INTO cliente (nombre, cedula, telefono) VALUES (?, ?, ?)", (nombre, cedula, telefono))
    con.commit()
    con.close()

def obtener_clientes():
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT * FROM cliente")
    clientes = cur.fetchall()
    con.close()
    return clientes

def obtener_cliente_por_id(id):
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT * FROM cliente WHERE id = ?", (id,))
    cliente = cur.fetchone()
    con.close()
    return cliente

def eliminar_cliente(id):
    con = conectar()
    cur = con.cursor()
    cur.execute("DELETE FROM cliente WHERE id = ?", (id,))
    con.commit()
    con.close()

def editar_cliente(id, nombre, cedula, telefono):
    con = conectar()
    cur = con.cursor()
    cur.execute("UPDATE cliente SET nombre = ?, cedula = ?, telefono = ? WHERE id = ?", (nombre, cedula, telefono, id))
    con.commit()
    con.close()

# PRODUCTOS
def agregar_producto(nombre, precio, vencimiento):
    con = conectar()
    cur = con.cursor()
    cur.execute("INSERT INTO producto (nombre, precio, vencimiento) VALUES (?, ?, ?)", (nombre, precio, vencimiento))
    con.commit()
    con.close()

def obtener_productos():
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT * FROM producto")
    productos = cur.fetchall()
    con.close()
    return productos

def obtener_producto_por_id(id):
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT * FROM producto WHERE id = ?", (id,))
    producto = cur.fetchone()
    con.close()
    return producto

def eliminar_producto(id):
    con = conectar()
    cur = con.cursor()
    cur.execute("DELETE FROM producto WHERE id = ?", (id,))
    con.commit()
    con.close()

def editar_producto(id, nombre, precio, vencimiento):
    con = conectar()
    cur = con.cursor()
    cur.execute("UPDATE producto SET nombre = ?, precio = ?, vencimiento = ? WHERE id = ?", (nombre, precio, vencimiento, id))
    con.commit()
    con.close()

# FACTURAS
def crear_factura(cliente_id, producto_id, fecha):  # Asegúrate de que los parámetros coincidan
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT precio FROM producto WHERE id = ?", (producto_id,))  # Cambiado de product_id a producto_id
    resultado = cur.fetchone()

    if resultado:
        monto = resultado[0]
        cur.execute("""
        INSERT INTO factura (cliente_id, producto_id, fecha, monto)
        VALUES (?, ?, ?, ?)""", (cliente_id, producto_id, fecha, monto))
        con.commit()
    con.close()

def obtener_facturas():
    con = conectar()
    cur = con.cursor()
    cur.execute("""
    SELECT factura.id, cliente.nombre, producto.nombre, producto.vencimiento, factura.fecha, factura.monto
    FROM factura
    JOIN cliente ON factura.cliente_id = cliente.id
    JOIN producto ON factura.producto_id = producto.id
    """)
    facturas = cur.fetchall()
    con.close()
    return facturas

def eliminar_factura(id):
    con = conectar()
    cur = con.cursor()
    cur.execute("DELETE FROM factura WHERE id = ?", (id,))
    con.commit()
    con.close()