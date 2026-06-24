from typing import Optional

from fastapi import FastAPI, HTTPException, Query

from models import Category, Order, Product, UserRegistration

app = FastAPI(
    title="OOP & Pydantic Deep-Dive API",
    description=(
        "A learning project demonstrating Python OOP principles and Pydantic v2 "
        "validation in a FastAPI application."
    ),
    version="1.0.0",
)

# In-memory data stores 
products_db: list[Product] = []

# POST /register

@app.post("/register", summary="Register a new user")
def register_user(user: UserRegistration) -> dict:
    """
    Accept a **UserRegistration** payload and return the user data
    with both password fields removed for security.
    """
    user_data = user.model_dump(exclude={"password", "confirm_password"})
    # Convert date to ISO string so it serialises cleanly in JSON
    user_data["joined_date"] = str(user_data["joined_date"])
    return {"message": "User registered successfully.", "user": user_data}

# POST /products

@app.post("/products", status_code=201, summary="Create a new product")
def create_product(product: Product) -> dict:
    """
    Accept a **Product** payload, persist it in the in-memory store,
    and return the created product.
    """
    # Prevent duplicate IDs
    if any(p.id == product.id for p in products_db):
        raise HTTPException(
            status_code=409,
            detail=f"A product with id={product.id} already exists.",
        )
    products_db.append(product)
    return {"message": "Product created.", "product": product.model_dump()}


# GET /products

@app.get("/products", summary="List all products")
def list_products(
    category: Optional[Category] = Query(
        default=None,
        description="Filter products by category (electronics | clothing | food | other).",
    )
) -> dict:
    """
    Return all stored products.  Pass an optional **?category=** query
    parameter to filter the results.
    """
    results = products_db
    if category is not None:
        results = [p for p in results if p.category == category]
    return {
        "count": len(results),
        "products": [p.model_dump() for p in results],
    }


# POST /orders

@app.post("/orders", summary="Place an order")
def place_order(order: Order) -> dict:
    """
    Accept an **Order** payload and return a brief summary that includes
    the dynamically computed `total_price`.
    """
    return {
        "message": "Order placed successfully.",
        "summary": {
            "order_id":    order.order_id,
            "customer":    order.customer.username,
            "item_count":  len(order.items),
            "total_price": round(order.total_price, 2),
        },
    }


# Entry-point

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
