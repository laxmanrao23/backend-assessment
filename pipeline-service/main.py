from fastapi import FastAPI, HTTPException
from sqlalchemy.orm import Session
from database import engine, Base, SessionLocal
from models.customer import Customer
from services.ingestion import ingest_data

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# create tables
Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "FastAPI running"}

@app.post("/api/ingest")
def ingest():
    count = ingest_data()
    return {"status": "success", "records_processed": count}

@app.get("/api/customers")
def get_customers(page: int = 1, limit: int = 10):
    db = SessionLocal()
    offset = (page - 1) * limit

    customers = db.query(Customer).offset(offset).limit(limit).all()
    total = db.query(Customer).count()

    return {
        "data": [c.to_dict() for c in customers],
        "total": total,
        "page": page,
        "limit": limit
    }


@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str):
    db = SessionLocal()

    customer = db.query(Customer).filter(Customer.customer_id == customer_id).first()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    return customer.to_dict()