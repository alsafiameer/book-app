from flask import Blueprint, request, jsonify
from controllers.seller_controller import SellerController

seller_routes = Blueprint('seller_routes', __name__)
seller_controller = SellerController()

@seller_routes.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    return seller_controller.login(username, password)

@seller_routes.route('/add_book', methods=['POST'])
def add_book():
    data = request.json
    title = data.get('title')
    author = data.get('author')
    price = data.get('price')
    return seller_controller.add_book(title, author, price)

@seller_routes.route('/my_books', methods=['GET'])
def my_books():
    seller_id = request.args.get('seller_id')
    return seller_controller.view_listings(seller_id)