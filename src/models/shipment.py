class Shipment:
    def __init__(self, id, shipment_company_id, book_id, status):
        self.id = id
        self.shipment_company_id = shipment_company_id
        self.book_id = book_id
        self.status = status

    def create_shipment(self):
        # Logic to create a shipment
        pass

    def update_status(self, new_status):
        self.status = new_status
        # Logic to update shipment status in the database
        pass

    def get_shipment_details(self):
        # Logic to retrieve shipment details
        return {
            "id": self.id,
            "shipment_company_id": self.shipment_company_id,
            "book_id": self.book_id,
            "status": self.status
        }