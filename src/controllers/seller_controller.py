class SellerController:
    def __init__(self, user_model, book_model):
        self.user_model = user_model
        self.book_model = book_model

    def login(self, username, password):
        user = self.user_model.authenticate(username, password)
        if user and user.role == 'seller':
            return {"message": "Login successful", "user_id": user.id}
        return {"message": "Invalid credentials"}, 401

    def add_book(self, title, author, price, seller_id):
        book = self.book_model.create_book(title, author, price, seller_id)
        return {"message": "Book added successfully", "book_id": book.id}

    def view_listings(self, seller_id):
        books = self.book_model.get_books_by_seller(seller_id)
        return {"books": books}