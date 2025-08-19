# Orchestration API

## Objective

The goal of this assignment is to build an API to orchestrate the creation of transactions and receivables (such as a payment service). 
It's important to assure data consistency.
Implement the assignment using any programming language or framework of your choice (ideally the one you feel more confident with). 
Feel free to use the tools and technologies you are most comfortable with.

### Provided Resources

- We have provided an API using [json-server](https://github.com/typicode/json-server) that already includes endpoints
  to manage transactions and receivables (do not re-implement them).  You must use the provided json-server as a database for development purposes. 
**If you're unfamiliar with json-server, please take some time to explore its functionalities before proceeding with the assignment**.
- An API for the Numerator service to generate unique IDs. **NOTE: This is one of the most relevant parts of the challenge. 
You must use the Numerator API (do not use any other id generation service, such as UUID). There are different ways to implement this - each with its own trade-offs - 
implement the one you think that works better for this scenario**

### Task: Create Orchestration API

The goal of this assignment is to build an API that processes and stores transactions initiated by a merchant, ensuring correct
fee deduction and the creation of corresponding receivables.

A created transaction must include:

- A unique ID created using Numerator API - remember we expect a smart usage choice here.
- The total transaction amount, formatted as a decimal string.
- A description of the transaction, for example, "T-Shirt Black M".
- Payment method: **debit_card** or **credit_card**.
- The card number (only the last 4 digits should be stored and returned, as it is sensitive information).
- The name of the cardholder.
- Card expiration date in MM/YY format.
- Card CVV.

When creating a transaction, **a merchant receivable must also be created**, a receivable represents the portion
of the transaction amount that goes to the merchant after deducting the applicable fee.

#### Rules for Creating Receivables

| Transaction Type | Receivable Status | Payment Date                     | Fee |
|------------------|-------------------|----------------------------------|-----|
| **Debit Card**   | `paid`            | Same as creation date (D + 0)    | 2%  |
| **Credit Card**  | `waiting_funds`   | Creation date + 30 days (D + 30) | 4%  |

**Example**: If a receivable is created with a value of ARS 100.00 from a transaction with a **credit_card**, the
merchant will receive ARS 96.00 (fee is calculated based on transaction's total amount).

### Unique ID Generation with Numerator API

It is essential that **_transactions and receivables_** have unique IDs generated. The **numerator** service
simulates an external system that helps you implement your own ID generation logic.

**Note**: The numerator API returns a number for the generated IDs but json-server expects strings for IDs, you'll need
to convert the number into a string format.

## Setup

### Start provided services

```
docker compose up
```

This will expose:

1. In http://0.0.0.0:8080/ the API for managing transactions and receivables
2. In http://0.0.0.0:3000/ the API for ids generation.
3. In http://0.0.0.0:8000/ the Orchestation API 

## API Services Overview

### Transactions

| Endpoint           | Method   | Description                                                          | Request Body                                                                                                                                                                                            |
|--------------------|----------|----------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `transactions`     | `GET`    | List all transactions.                                               | -                                                                                                                                                                                                       |
| `transactions/:id` | `GET`    | Get details of a specific transaction by ID.                         | -                                                                                                                                                                                                       |
| `transactions`     | `POST`   | Create a new transaction. Use numerator-api to generate a unique ID. | `{ "id": <string>, "value": "250.00", "description": "T-Shirt", "method": "credit_card", "cardNumber": "2222", "cardHolderName": "Simplenube Store", "cardExpirationDate": "04/28", "cardCvv": "222" }` |
| `transactions/:id` | `DELETE` | Delete a transaction by ID.                                          | -                                                                                                                                                                                                       |

### Receivables

| Endpoint          | Method   | Description                                                         | Request Body                                                                                                                                                                     |
|-------------------|----------|---------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `receivables`     | `GET`    | List all receivables.                                               | -                                                                                                                                                                                |
| `receivables/:id` | `GET`    | Get details of a specific receivable by ID.                         | -                                                                                                                                                                                |
| `receivables`     | `POST`   | Create a new receivable. Use numerator-api to generate a unique ID. | `{ "id": <string>, "transaction_id": <string>, "status": "waiting_funds", "create_date": "2022-05-20T19:20:14.576-03:00", "subtotal": "250", "discount": "10", "total": "240" }` |
| `receivables/:id` | `DELETE` | Delete a receivable by ID.                                          | -                                                                                                                                                                                |


