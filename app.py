from flask import Flask
from routes.ProductoRoutes import productos_bp
from routes.PedidoRoutes import pedidos_bp
from repositories.ProductoRepository import inicializar_productos
from repositories.PedidoRepository import inicializar_pedidos

app = Flask(__name__)

inicializar_productos()
inicializar_pedidos()


app.register_blueprint(productos_bp)
app.register_blueprint(pedidos_bp)

if __name__ == "__main__":
    app.run(debug=True)