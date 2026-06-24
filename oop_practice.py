import math
from abc import ABC, abstractmethod


# 1. Vehicle Hierarchy

class Vehicle:
    """Base class representing any motorised vehicle."""

    def __init__(self, make: str, model: str, year: int, fuel_type: str) -> None:
        self.make = make
        self.model = model
        self.year = year
        self.fuel_type = fuel_type
        self._engine_running = False

    def start_engine(self) -> str:
        """Start the vehicle's engine."""
        self._engine_running = True
        return f"{self.make} {self.model} engine started."

    def stop_engine(self) -> str:
        """Stop the vehicle's engine."""
        self._engine_running = False
        return f"{self.make} {self.model} engine stopped."

    def get_info(self) -> dict:
        """Return a dictionary of the vehicle's basic attributes."""
        return {
            "make": self.make,
            "model": self.model,
            "year": self.year,
            "fuel_type": self.fuel_type,
        }


class Car(Vehicle):
    """A Vehicle subclass representing a car."""

    def __init__(
        self,
        make: str,
        model: str,
        year: int,
        fuel_type: str,
        num_doors: int = 4,
    ) -> None:
        super().__init__(make, model, year, fuel_type)
        self.num_doors = num_doors

    def open_trunk(self) -> str:
        """Open the car's trunk."""
        return f"{self.make} {self.model} trunk is now open."

    def get_info(self) -> dict:
        """Extend the base vehicle info with car-specific fields."""
        info = super().get_info()
        info["num_doors"] = self.num_doors
        info["type"] = "Car"
        return info


class Motorcycle(Vehicle):
    """A Vehicle subclass representing a motorcycle."""

    def __init__(
        self,
        make: str,
        model: str,
        year: int,
        fuel_type: str,
        has_sidecar: bool = False,
    ) -> None:
        super().__init__(make, model, year, fuel_type)
        self.has_sidecar = has_sidecar

    def pop_wheelie(self) -> str:
        """Perform a wheelie (front wheel lift)."""
        return f"{self.make} {self.model} pops a wheelie!"

    def get_info(self) -> dict:
        """Extend the base vehicle info with motorcycle-specific fields."""
        info = super().get_info()
        info["has_sidecar"] = self.has_sidecar
        info["type"] = "Motorcycle"
        return info


# 2. Shape Area Calculator (Abstract Base Class)

class Shape(ABC):
    """Abstract base class for geometric shapes."""

    @abstractmethod
    def area(self) -> float:
        """Calculate and return the area of the shape."""
        ...

    def describe(self) -> str:
        """Return a human-readable description including the area."""
        return f"{self.__class__.__name__} with area {self.area():.2f}"


class Circle(Shape):
    """A circle defined by its radius."""

    def __init__(self, radius: float) -> None:
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius ** 2


class Rectangle(Shape):
    """A rectangle defined by width and height."""

    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


class Triangle(Shape):
    """A triangle defined by base and height."""

    def __init__(self, base: float, height: float) -> None:
        self.base = base
        self.height = height

    def area(self) -> float:
        return 0.5 * self.base * self.height


# 3. Simple Bank Account (Encapsulation & Properties)

class BankAccount:
    """
    A simple bank account with a fully private balance.

    The balance can only be read via the `balance` property and
    modified through `deposit` / `withdraw` — never set directly.
    """

    def __init__(self, owner: str, initial_balance: float = 0.0) -> None:
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")
        self.owner = owner
        self.__balance = initial_balance  # name-mangled private attribute

    @property
    def balance(self) -> float:
        """Read-only access to the current balance."""
        return self.__balance

    def deposit(self, amount: float) -> None:
        """Deposit a positive amount into the account."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        print(f"Deposited ${amount:.2f}. New balance: ${self.__balance:.2f}")

    def withdraw(self, amount: float) -> bool:
        """
        Withdraw a positive amount from the account.
        Returns True on success, False if insufficient funds.
        """
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            print("Insufficient funds.")
            return False
        self.__balance -= amount
        print(f"Withdrew ${amount:.2f}. New balance: ${self.__balance:.2f}")
        return True

    def __str__(self) -> str:
        return f"BankAccount(owner='{self.owner}', balance=${self.__balance:.2f})"

    def __repr__(self) -> str:
        return self.__str__()


# Quick smoke-test (runs only when executed directly)

if __name__ == "__main__":
    # --- Vehicle ---
    car = Car("Toyota", "Camry", 2023, "petrol")
    moto = Motorcycle("Harley-Davidson", "Sportster", 2022, "petrol", has_sidecar=True)
    print(car.start_engine())
    print(car.open_trunk())
    print(car.get_info())
    print(moto.pop_wheelie())
    print(moto.get_info())
    print(moto.stop_engine())

    # Shapes
    shapes: list[Shape] = [Circle(5), Rectangle(4, 6), Triangle(3, 8)]
    for s in shapes:
        print(s.describe())

    # BankAccount
    account = BankAccount("Alice", 1000)
    account.deposit(500)
    account.withdraw(200)
    account.withdraw(99999)   # should return False
    print(f"Balance: ${account.balance:.2f}")
    print(account)            # uses __str__
