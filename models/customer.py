
from dataclasses import dataclass
import re


@dataclass
class Customer:
    customer_id: str
    name: str
    email: str
    phone: str

    def __post_init__(self):
        self.customer_id = self.customer_id.strip()
        self.name = self.name.strip()
        self.email = self.email.strip()
        self.phone = self.phone.strip()

        # Validate customer name
        if not self.name:
            raise ValueError("Customer name cannot be empty.")

        # Validate email address
        if not re.fullmatch(
            r"[^@\s]+@[^@\s]+\.[^@\s]+",
            self.email
        ):
            raise ValueError("Enter a valid email address.")

        # Validate phone number
        if not re.fullmatch(r"[0-9+()-]{7,20}", self.phone):
            raise ValueError("Enter a valid phone number.")

   
    def to_dict(self):
        return {
            "customer_id": self.customer_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone
        }

    @classmethod
    def from_dict(cls, data):
        return cls(**data)
