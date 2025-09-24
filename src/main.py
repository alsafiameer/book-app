from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///books.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Import routes
from routes.seller_routes import seller_routes
from routes.buyer_routes import buyer_routes
from routes.shipment_routes import shipment_routes

app.register_blueprint(seller_routes)
app.register_blueprint(buyer_routes)
app.register_blueprint(shipment_routes)

if __name__ == '__main__':
    db.create_all()  # Create database tables
    app.run(debug=True)  # Start the server in debug mode