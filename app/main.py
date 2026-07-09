# from fastapi import FastAPI
# from app.database import engine
# from app import models

# models.Base.metadata.create_all(bind=engine)

# app = FastAPI()

# @app.get("/")
# def home():
#     return {"message": "Welcome to E-Commerce FastAPI Project"}


# from fastapi import FastAPI
# from app.database import engine
# from app import models
# from app.routers import users
# from app.routers import categories

# models.Base.metadata.create_all(bind=engine)

# app = FastAPI(title="E-Commerce API")

# app.include_router(users.router)
# app.include_router(categories.router)

# @app.get("/")
# def home():
#     return {"message": "Welcome to E-Commerce FastAPI Project"}
from fastapi import FastAPI
from app.database import engine
from app import models
from app.routers import users
from app.routers import categories
from app.routers import suppliers
from app.routers import products
from app.routers import cart
from app.routers import orders
from app.routers import order_details
from app.routers import payment
from app import auth
# Create database tables
models.Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(title="E-Commerce API")

# Include routers
app.include_router(users.router)
app.include_router(categories.router)
app.include_router(suppliers.router)
app.include_router(products.router)
app.include_router(cart.router)
app.include_router(orders.router)
app.include_router(order_details.router)
app.include_router(payment.router)
app.include_router(auth.router)


# Home route
@app.get("/")
def home():
    return {"message": "Welcome to E-Commerce FastAPI Project"}