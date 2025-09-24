class Book:
    def __init__(self, id, title, author, price, seller_id):
        self.id = id
        self.title = title
        self.author = author
        self.price = price
        self.seller_id = seller_id

    def add_book(self):
        # Logic to add the book to the database
        pass

    def get_book_details(self):
        # Logic to retrieve book details from the database
        pass

    def update_book_info(self, title=None, author=None, price=None):
        # Logic to update book information in the database
        if title:
            self.title = title
        if author:
            self.author = author
        if price:
            self.price = price
        # Save changes to the database
        pass