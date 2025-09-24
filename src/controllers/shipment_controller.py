class ShipmentController:
    def __init__(self, shipment_service):
        self.shipment_service = shipment_service

    def create_shipment_offer(self, shipment_data):
        return self.shipment_service.create_offer(shipment_data)

    def get_shipment_options(self, book_id):
        return self.shipment_service.get_options(book_id)

    def update_shipment_status(self, shipment_id, status):
        return self.shipment_service.update_status(shipment_id, status)

    def get_shipment_details(self, shipment_id):
        return self.shipment_service.get_details(shipment_id)