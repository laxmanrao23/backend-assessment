import requests
from database import SessionLocal
from models.customer import Customer
from datetime import datetime

FLASK_URL = "http://mock-server:5000/api/customers"

def ingest_data():
    db = SessionLocal()

    page = 1
    limit = 10
    total_processed = 0

    while True:
        response = requests.get(f"{FLASK_URL}?page={page}&limit={limit}")
        data = response.json()

        customers = data.get("data", [])

        if not customers:
            break

        for c in customers:
            existing = db.query(Customer).filter(Customer.customer_id == c["customer_id"]).first()

            if existing:
                # update
                existing.first_name = c["first_name"]
                existing.last_name = c["last_name"]
                existing.email = c["email"]
                existing.phone = c["phone"]
                existing.address = c["address"]
                existing.date_of_birth = datetime.strptime(c["date_of_birth"], "%Y-%m-%d")
                existing.account_balance = c["account_balance"]
                existing.created_at = datetime.fromisoformat(c["created_at"])
            else:
                # insert
                new_customer = Customer(
                    customer_id=c["customer_id"],
                    first_name=c["first_name"],
                    last_name=c["last_name"],
                    email=c["email"],
                    phone=c["phone"],
                    address=c["address"],
                    date_of_birth=datetime.strptime(c["date_of_birth"], "%Y-%m-%d"),
                    account_balance=c["account_balance"],
                    created_at=datetime.fromisoformat(c["created_at"])
                )
                db.add(new_customer)

            total_processed += 1

        db.commit()
        page += 1

    db.close()

    return total_processed