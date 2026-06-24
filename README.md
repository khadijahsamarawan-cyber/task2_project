# Task 2 – Python OOP & Pydantic Deep Dive

## Project Structure

─ oop_practice.py   # OOP fundamentals: inheritance, ABCs, encapsulation
─ models.py         # Pydantic v2 data models
─ main.py           # FastAPI application with 4 endpoints
─ README.md


## What is Pydantic and Why Does FastAPI Rely on It?

**Pydantic** is a Python library that enforces data types and validation rules on ordinary Python classes using standard type annotations. When you define a Pydantic 'BaseModel', every field is automatically parsed and validated at the moment an instance is created: strings are checked for length and pattern constraints, numbers are bounded, email addresses are verified, custom cross-field rules run through validators, and missing required fields raise clear error messages — all without writing a single line of manual validation code.

FastAPI is built *entirely* on top of Pydantic. Every request body, query parameter, and response schema you declare in a FastAPI route is a Pydantic model under the hood. This tight integration gives FastAPI three critical superpowers: (1) **automatic request parsing** — incoming JSON is deserialised and validated before your route function even runs, so you never receive malformed data; (2) **automatic OpenAPI documentation** — FastAPI reads the field definitions and validators from your models and generates interactive Swagger UI and ReDoc pages with zero extra work; and (3) **serialisation safety** — when you return a model instance from a route, FastAPI uses Pydantic to convert it to JSON, guaranteeing that the response matches the schema you declared. In short, Pydantic acts as the contract layer between the outside world and your Python code, making FastAPI applications simultaneously safe, self-documenting, and concise.

## API Endpoints

| Method | Path         | Description                                      |
|--------|--------------|--------------------------------------------------|
| POST   | `/register`  | Register a user (passwords excluded from response)|
| POST   | `/products`  | Add a product to the in-memory catalogue         |
| GET    | `/products`  | List products; filter with `?category=`          |
| POST   | `/orders`    | Place an order and receive a total-price summary |

## Running Locally

```bash
pip install fastapi uvicorn pydantic[email]
uvicorn main:app --reload
```

Then open **http://127.0.0.1:8000/docs** for the interactive Swagger UI.
