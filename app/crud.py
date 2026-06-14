from sqlalchemy.orm import Session
from app import models, schemas
from app.logger import logger
def create_customer(db: Session, customer: schemas.CustomerCreate):
    db_customer = models.Customer(**customer.dict())
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    logger.info(f"Customer created: {db_customer.id}")
    return db_customer
def get_customers(db: Session, skip: int = 0, limit: int = 10):
    logger.info("Fetching customer list")
    return db.query(models.Customer).offset(skip).limit(limit).all()

def get_customer(db: Session, customer_id: int):
    customer = db.query(models.Customer).filter(
        models.Customer.id == customer_id
    ).first()
    if customer:
        logger.info(f"Customer found: {customer_id}")
    else:
        logger.warning(f"Customer not found: {customer_id}")
    return customer
def update_customer(
    db: Session,
    customer_id: int,
    customer_update: schemas.CustomerUpdate
):
    customer = get_customer(db, customer_id)
    if not customer:
        return None
    for key, value in customer_update.dict(
        exclude_unset=True
    ).items():
        setattr(customer, key, value)
    db.commit()
    db.refresh(customer)
    logger.info(f"Customer updated: {customer_id}")
    return customer
def delete_customer(db: Session, customer_id: int):
    customer = get_customer(db, customer_id)
    if not customer:
        return None
    db.delete(customer)
    db.commit()
    logger.info(f"Customer deleted: {customer_id}")
    return customer
def count_orders(db):
    return db.query(models.Order).count()

def count_products(db):
    return db.query(models.Product).count()

def count_employees(db):
    return db.query(models.Employee).count()

def count_offices(db):
    return db.query(models.Office).count()

def count_payments(db):
    return db.query(models.Payment).count()

def count_orderdetails(db):
    return db.query(models.OrderDetail).count()

def count_productlines(db):
    return db.query(models.ProductLine).count()
