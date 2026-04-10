# Realizador Por: Richie Rosario #2914-1648

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
import database

database.crear_tablas()

@app.route('/')
def index():
    return render_template('index.html')

# CLIENTES
@app.route('/clientes', methods=['GET', 'POST'])
def clientes():
    if request.method == 'POST':
        if 'nombre' in request.form:
            nombre = request.form['nombre']
            cedula = request.form['cedula']
            telefono = request.form['telefono']
            database.agregar_cliente(nombre, cedula, telefono)
        elif 'edit_id' in request.form:
            id = request.form['edit_id']
            nombre = request.form['edit_nombre']
            cedula = request.form['edit_cedula']
            telefono = request.form['edit_telefono']
            database.editar_cliente(id, nombre, cedula, telefono)
        return redirect('/clientes')
    clientes = database.obtener_clientes()
    return render_template('clientes.html', clientes=clientes)

@app.route('/eliminar_cliente/<int:id>')
def eliminar_cliente(id):
    database.eliminar_cliente(id)
    return redirect('/clientes')

@app.route('/editar_cliente/<int:id>', methods=['GET', 'POST'])
def editar_cliente(id):
    if request.method == 'POST':
        nombre = request.form['edit_nombre']
        cedula = request.form['edit_cedula']
        telefono = request.form['edit_telefono']
        database.editar_cliente(id, nombre, cedula, telefono)
        return redirect('/clientes')
    cliente = database.obtener_cliente_por_id(id)
    return render_template('editar_cliente.html', cliente=cliente)

# PRODUCTOS
@app.route('/productos', methods=['GET', 'POST'])
def productos():
    if request.method == 'POST':
        if 'nombre' in request.form:
            nombre = request.form['nombre']
            precio = float(request.form['precio'])
            vencimiento = request.form['vencimiento']
            database.agregar_producto(nombre, precio, vencimiento)
        elif 'edit_id' in request.form:
            id = request.form['edit_id']
            nombre = request.form['edit_nombre']
            precio = float(request.form['edit_precio'])
            vencimiento = request.form['edit_vencimiento']
            database.editar_producto(id, nombre, precio, vencimiento)
        return redirect('/productos')
    productos = database.obtener_productos()
    return render_template('productos.html', productos=productos)

@app.route('/eliminar_producto/<int:id>')
def eliminar_producto(id):
    database.eliminar_producto(id)
    return redirect('/productos')

@app.route('/editar_producto/<int:id>', methods=['GET', 'POST'])
def editar_producto(id):
    if request.method == 'POST':
        nombre = request.form['edit_nombre']
        precio = float(request.form['edit_precio'])
        vencimiento = request.form['edit_vencimiento']
        database.editar_producto(id, nombre, precio, vencimiento)
        return redirect('/productos')
    producto = database.obtener_producto_por_id(id)
    return render_template('editar_producto.html', producto=producto)

# FACTURAS
@app.route('/facturas', methods=['GET', 'POST'])
def facturas():
    if request.method == 'POST':
        cliente_id = request.form['cliente_id']
        producto_id = request.form['producto_id']
        fecha = request.form['fecha']
        database.crear_factura(cliente_id, producto_id, fecha)
        return redirect('/facturas')
    facturas = database.obtener_facturas()
    clientes = database.obtener_clientes()
    productos = database.obtener_productos()
    return render_template('facturas.html', facturas=facturas, clientes=clientes, productos=productos)

@app.route('/eliminar_factura/<int:id>')
def eliminar_factura(id):
    database.eliminar_factura(id)
    return redirect('/facturas')

if __name__ == '__main__':
    app.run(debug=True)