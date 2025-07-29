# Orchestration API

## Overview

The Orchestration API is designed to manage transactions and receivables for merchants, ensuring data consistency and proper fee deductions. This API leverages Domain-Driven Design (DDD) and Clean Architecture principles to maintain a clear separation of concerns and enhance maintainability.

## Features

- **Transaction Management**: Create and manage transactions with unique IDs generated through the Numerator API.
- **Receivable Management**: Automatically create receivables associated with transactions, applying appropriate fees based on payment methods.
- **Concurrency Handling**: Implement idempotency to ensure safe handling of concurrent requests using Redis.
- **Flexible Fee Calculation**: Utilize the Strategy pattern to determine fees based on the type of card used for transactions.

## Project Structure

The project is organized into several key directories:

- **src/orchestration_api**: Contains the main application code.
  - **api**: Defines API routes and schemas.
  - **domain**: Contains core business logic, entities, and repositories.
  - **application**: Implements use cases and data transfer objects (DTOs).
  - **infrastructure**: Handles external integrations, including database and HTTP clients.
  - **tests**: Contains unit and integration tests.

## Setup Instructions

1. **Clone the Repository**: 
   ```
   git clone <repository-url>
   cd orchestration_api
   ```

2. **Install Dependencies**: 
   ```
   pip install -r requirements.txt
   ```

3. **Start Services**: 
   Use Docker to start the required services:
   ```
   docker compose up
   ```

4. **Run the Application**: 
   Execute the main application:
   ```
   python src/orchestration_api/main.py
   ```

## Usage

- **Create a Transaction**: Send a POST request to `/transactions` with the required transaction details.
- **List Transactions**: Send a GET request to `/transactions` to retrieve all transactions.
- **Create a Receivable**: Receivables are automatically created upon transaction creation.

## Testing

The project includes unit and integration tests to ensure functionality and reliability. To run the tests, use:
```
pytest
```

## Bonus Features

If time permits, consider implementing additional features such as:

- **Receivable Totals Calculation**: An endpoint to calculate total receivables per period.
- **Enhanced Transaction Listing**: An endpoint to return detailed transaction information.

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for discussion.