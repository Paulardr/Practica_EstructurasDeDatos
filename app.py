from flask import Flask
from routes.ProductoRoutes import productos_bp
from routes.PedidoRoutes import pedidos_bp

app = Flask(__name__)

app.register_blueprint(productos_bp)
app.register_blueprint(pedidos_bp)

if __name__ == "__main__":
    app.run(debug=True)