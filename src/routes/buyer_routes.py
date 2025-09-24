from flask import Blueprint, request, jsonify
from controllers.buyer_controller import BuyerController

buyer_routes = Blueprint('buyer_routes', __name__)
buyer_controller = BuyerController()

@buyer_routes.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    return buyer_controller.login(username, password)

@buyer_routes.route('/browse', methods=['GET'])
def browse_books():
    return buyer_controller.browse_books()

@buyer_routes.route('/purchase/<int:book_id>', methods=['POST'])
def purchase_book(book_id):
    data = request.json
    buyer_id = data.get('buyer_id')
    return buyer_controller.purchase_book(buyer_id, book_id)