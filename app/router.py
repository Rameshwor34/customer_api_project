from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import crud, schemas
import asyncio
router = APIRouter()
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
@router.post(
    "/customers",
    response_model=schemas.CustomerOut
)
def create_customer(
    customer: schemas.CustomerCreate,
    db: Session = Depends(get_db)
):
    return crud.create_customer(db, customer)
@router.get("/customers")
def get_customers(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    return crud.get_customers(db, skip, limit)
@router.get("/customers/{customer_id}")
def get_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):
    customer = crud.get_customer(db, customer_id)
    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )
    return customer
@router.put("/customers/{customer_id}")
def update_customer(
    customer_id: int,
    customer: schemas.CustomerUpdate,
    db: Session = Depends(get_db)
):
    updated_customer = crud.update_customer(
        db,
        customer_id,
        customer
    )
    if not updated_customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )
    return updated_customer
@router.delete("/customers/{customer_id}")
def delete_customer(
    customer_id: int,
    db: Session = Depends(get_db)
):
    deleted_customer = crud.delete_customer(
        db,
        customer_id
    )
    if not deleted_customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )
    return {"message": "Customer deleted"}
@router.get("/customers/count")
def customers_count(db: Session = Depends(get_db)):
    return {"customers": crud.count_customers(db)}
@router.get("/orders/count")
def orders_count(db: Session = Depends(get_db)):
    return {"orders": crud.count_orders(db)}
@router.get("/products/count")
def products_count(db: Session = Depends(get_db)):
    return {"products": crud.count_products(db)}
@router.get("/employees/count")
def employees_count(db: Session = Depends(get_db)):
    return {"employees": crud.count_employees(db)}
async def get_customers(db):
    return crud.count_customers(db)

async def get_orders(db):
    return crud.count_orders(db)

async def get_products(db):
    return crud.count_products(db)

async def get_employees(db):
    return crud.count_employees(db)

async def get_offices(db):
    return crud.count_offices(db)

async def get_payments(db):
    return crud.count_payments(db)

async def get_orderdetails(db):
    return crud.count_orderdetails(db)

async def get_productlines(db):
    return crud.count_productlines(db)
@router.get("/overall_counts")
async def overall_counts(db: Session = Depends(get_db)):

    results = await asyncio.gather(
        get_customers(db),
        get_orders(db),
        get_products(db),
        get_employees(db),
        get_offices(db),
        get_payments(db),
        get_orderdetails(db),
        get_productlines(db)
    )

    return {
        "customers": results[0],
        "orders": results[1],
        "products": results[2],
        "employees": results[3],
        "offices": results[4],
        "payments": results[5],
        "orderdetails": results[6],
        "productlines": results[7]
    }
