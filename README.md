# Book Selling Application

This is a book selling application that allows sellers to log in and add their books, buyers to create accounts and purchase books, and shipment companies to create accounts to provide delivery offers.

## Features

- **User Authentication**: Sellers and buyers can create accounts and log in.
- **Book Management**: Sellers can add, update, and view their book listings.
- **Book Purchasing**: Buyers can browse available books and make purchases.
- **Shipment Offers**: Shipment companies can create accounts and provide delivery offers for purchased books.

## Project Structure

```
book-selling-app
├── src
│   ├── main.py                # Entry point of the application
│   ├── models
│   │   ├── user.py            # User model for authentication and user management
│   │   ├── book.py            # Book model for managing book details
│   │   └── shipment.py        # Shipment model for handling delivery information
│   ├── controllers
│   │   ├── seller_controller.py # Controller for seller-related actions
│   │   ├── buyer_controller.py  # Controller for buyer-related actions
│   │   └── shipment_controller.py # Controller for shipment-related actions
│   ├── routes
│   │   ├── seller_routes.py    # Routes for seller actions
│   │   ├── buyer_routes.py     # Routes for buyer actions
│   │   └── shipment_routes.py   # Routes for shipment actions
│   └── utils
│       └── auth.py            # Utility functions for authentication
├── requirements.txt            # Project dependencies
└── README.md                   # Project documentation
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd book-selling-app
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the application:
   ```
   python src/main.py
   ```

## Usage Guidelines

- Sellers can register and log in to add their books.
- Buyers can create accounts to browse and purchase books.
- Shipment companies can register to provide delivery options for purchased books.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or features you would like to add.