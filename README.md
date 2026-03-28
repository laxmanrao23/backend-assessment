-->Backend Developer Assessment

Candidate Name:-
Laxman Rao Savirigapu

-->About the Project

This project is a simple data pipeline built using Python.
It consists of three services:

Flask → provides mock customer data
FastAPI → fetches and stores data
PostgreSQL → stores the data

The flow is:

Flask → FastAPI → PostgreSQL
🛠 Technologies Used
Python
Flask
FastAPI
PostgreSQL
SQLAlchemy
Docker
-->Project Structure
backend-assessment/
├── docker-compose.yml
├── mock-server/
├── pipeline-service/

----->How to Run

Run the following command:

docker-compose up --build
🌐 APIs
Flask (Mock API)

Get customers:

http://localhost:5000/api/customers?page=1&limit=5
FastAPI

Swagger:

http://localhost:8000/docs
Ingest Data
POST /api/ingest

This will fetch data from Flask and store it in PostgreSQL.

Get Customers
GET /api/customers?page=1&limit=5
Get Customer by ID
GET /api/customers/{customer_id}

⚠️ Note

If containers are restarted using:

docker-compose down -v

Database will be cleared, so ingestion needs to be done again.

✅ What I Implemented

Customer data API using Flask
Data ingestion using FastAPI
Pagination support
PostgreSQL integration
Docker setup for all services

--->>Conclusion:-

This project helped me understand how to connect multiple services and build a simple data pipeline using Python and Docker