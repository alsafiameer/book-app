from flask import Blueprint, request, jsonify
from ..controllers.shipment_controller import ShipmentController

shipment_routes = Blueprint('shipment_routes', __name__)
shipment_controller = ShipmentController()

@shipment_routes.route('/shipments', methods=['POST'])
def create_shipment():
    data = request.json
    shipment = shipment_controller.create_shipment(data)
    return jsonify(shipment), 201

@shipment_routes.route('/shipments/<int:shipment_id>', methods=['GET'])
def get_shipment(shipment_id):
    shipment = shipment_controller.get_shipment(shipment_id)
    if shipment:
        return jsonify(shipment), 200
    return jsonify({'message': 'Shipment not found'}), 404

@shipment_routes.route('/shipments/<int:shipment_id>', methods=['PUT'])
def update_shipment(shipment_id):
    data = request.json
    updated_shipment = shipment_controller.update_shipment(shipment_id, data)
    if updated_shipment:
        return jsonify(updated_shipment), 200
    return jsonify({'message': 'Shipment not found or update failed'}), 404

@shipment_routes.route('/shipments', methods=['GET'])
def list_shipments():
    shipments = shipment_controller.list_shipments()
    return jsonify(shipments), 200