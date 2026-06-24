import re
from datetime import date
from decimal import Decimal
from enum import Enum
from typing import Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    field_validator,
    model_validator,
)

# Enums

class Category(str, Enum):
    ELECTRONICS = "electronics"
    CLOTHING    = "clothing"
    FOOD        = "food"
    OTHER       = "other"


# 1. UserRegistration

class UserRegistration(BaseModel):
    """
    Validates a new user's registration payload.

    Rules:
      - username   : 3-20 alphanumeric characters
      - email      : valid e-mail address (EmailStr)
      - password   : minimum 8 characters
      - confirm_password : must match password
      - age        : 18 or older
      - bio        : optional free text
      - joined_date: defaults to today
    """

    username:         str           = Field(..., min_length=3, max_length=20)
    email:            EmailStr
    password:         str           = Field(..., min_length=8)
    confirm_password: str
    age:              int           = Field(..., ge=18)
    bio:              Optional[str] = None
    joined_date:      date          = Field(default_factory=date.today)

    @field_validator("username")
    @classmethod
    def username_alphanumeric(cls, value: str) -> str:
        """Ensure the username contains only letters and digits."""
        if not re.fullmatch(r"[A-Za-z0-9]+", value):
            raise ValueError("Username must be alphanumeric (letters and digits only).")
        return value

    @model_validator(mode="after")
    def passwords_match(self) -> "UserRegistration":
        """Ensure password and confirm_password are identical."""
        if self.password != self.confirm_password:
            raise ValueError("'password' and 'confirm_password' do not match.")
        return self


# 2. Product

class Product(BaseModel):
    """
    Represents a catalogue product.

    Rules:
      - price    : Decimal, must be strictly greater than 0
      - category : restricted to the Category enum
      - in_stock : defaults to True
      - tags     : a (possibly empty) list of strings
    Whitespace is automatically stripped from all string fields.
    """

    model_config = ConfigDict(str_strip_whitespace=True)

    id:       int
    name:     str
    price:    Decimal   = Field(..., gt=0, description="Price must be greater than 0.")
    category: Category
    in_stock: bool      = True
    tags:     list[str] = Field(default_factory=list)


# 3. OrderItem & Order

class OrderItem(BaseModel):
    """A single line item in an order: a Product with its quantity."""

    product:  Product
    quantity: int = Field(..., ge=1, description="Quantity must be at least 1.")


class Order(BaseModel):
    """
    A complete order submitted by a customer.

    The `total_price` property is computed dynamically from the line items
    and is therefore excluded from the model's stored fields.
    """

    order_id: str           # Changed from int to str to support IDs like "ORD-001"
    customer: UserRegistration
    items:    list[OrderItem]

    @property
    def total_price(self) -> Decimal:
        """Sum of (price × quantity) for every item in the order."""
        return sum(item.product.price * item.quantity for item in self.items)


# Quick smoke-test

if __name__ == "__main__":
    from pydantic import ValidationError

    # Valid user
    user = UserRegistration(
        username="alice123",
        email="alice@example.com",
        password="securepass",
        confirm_password="securepass",
        age=25,
        bio="Loves Python.",
    )
    print("User:", user.model_dump(exclude={"password", "confirm_password"}))

    # Password mismatch
    try:
        UserRegistration(
            username="bob99",
            email="bob@example.com",
            password="pass1234",
            confirm_password="wrong",
            age=30,
        )
    except ValidationError as exc:
        print("Expected error:", exc.errors()[0]["msg"])

    # Valid product
    product = Product(id=1, name="  Laptop  ", price="999.99", category="electronics")
    print("Product name (stripped):", product.name)
    print("Product price type:", type(product.price))

    # Order with total_price — order_id is now a string
    order = Order(
        order_id="ORD-1001",
        customer=user,
        items=[OrderItem(product=product, quantity=2)],
    )
    print(f"Order total: ${order.total_price:.2f}")
