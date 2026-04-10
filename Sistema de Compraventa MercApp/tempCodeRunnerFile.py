from flask import Flask, render_template, request, redirect
import database

app = Flask(__name__)
database.crear_tablas()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/clientes', methods=['GET', 'POST'])
def clientes():
    if request.method == 'POST':
        nombre = request.form['nombre']
        cedula = request.form['cedula']
        telefono = request.form['telefono']
        database.agregar_cliente(nombre, cedula, telefono)
        return redirect('/clientes')
    clientes = database.obtener_clientes()
    return render_template('clientes.html', clientes=clientes)

@app.route('/eliminar_cliente/<int:id>')
def eliminar_cliente(id):
    database.eliminar_cliente(id)
    return redirect('/clientes')

@app.route('/productos', methods=['GET', 'POST'])
def productos():
    if request.method == 'POST':
        nombre = request.form['nombre']
        precio = float(request.form['precio'])
        vencimiento = request.form['vencimiento']
        database.agregar_producto(nombre, precio, vencimiento)
        return redirect('/productos')
    productos = database.obtener_productos()
    return render_template('productos.html', productos=productos)

@app.route('/eliminar_producto/<int:id>')
def eliminar_producto(id):
    database.eliminar_producto(id)
    return redirect('/productos')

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