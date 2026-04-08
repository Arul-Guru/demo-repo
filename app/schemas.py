from pydantic import BaseModel, Field
from typing import Optional

class Products(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    color: str
    price: int = Field(gt=1, lt=100)
    quantity: Optional[int] = None




class ProductResponse(BaseModel):
    name: str
    price: int
    data: dict


