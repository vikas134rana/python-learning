# Lesson 22: Pydantic (DTOs & Runtime Validation)
#
# First, install pydantic inside your active .venv:
#   source .venv/bin/activate
#   python -m pip install pydantic
#
# Run this file with:
#   python ex22_pydantic.py
#
# (No hints — try from memory / your Lesson 22 notes!)

# TODO 1: Create a Pydantic model `OrderItem`:
#   - `name`: string (min length 2)
#   - `price`: float (must be greater than 0)
#   - `quantity`: int (default 1, must be at least 1)
from pydantic import BaseModel, Field, ValidationError


class OrderItem(BaseModel):
    name: str = Field(min_length=2)
    price: float = Field(gt=0)
    quantity: int = Field(ge=1, default=1)


# TODO 2: Create a Pydantic model `OrderRequest`:
#   - `customer`: string
#   - `items`: list of `OrderItem`
#   - `discount`: optional int (default None; if given, must be between 0 and 100 inclusive)
class OrderRequest(BaseModel):
    customer: str
    items: list[OrderItem]
    discount: int | None = Field(default=None, ge=0, le=100)  # not sure about optional


# TODO 3: Parse this raw JSON string directly into an `OrderRequest` object,
#   print the parsed Python object, and print it back as a plain Python dict.
raw_json = """
{
  "customer": "Vikas",
  "items": [
    {"name": "Keyboard", "price": "49.99", "quantity": 2},
    {"name": "Mouse", "price": 25.0}
  ],
  "discount": 0
}
"""

order_request = OrderRequest.model_validate_json(raw_json)
print(f"order_request: {order_request}")
order_request_dict = order_request.model_dump()
print(f"order_request_dict = {order_request_dict}")


# TODO 4: Try creating an INVALID `OrderItem` (e.g., name="X", price=-10),
#   catch the validation error, and print its error details cleanly.

try:
  order_item = OrderItem(name="X", quantity=-10)
  order_item.model_validate()
except ValidationError as e:
  print(f"{e}")  

