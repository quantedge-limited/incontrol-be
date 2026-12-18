from sqlmodel import SQLModel, Field
import uuid
from ..utils.helpers import timestamp

class Category(SQLModel, table=True):
    id: str = Field(default_factory=uuid.uuid4().hex(), primary_key=True)
    name: str = Field(max_length=100)
    is_active: bool = Field(default=True)
    created_on: str = Field(default_factory=timestamp())

    def __str__(self):
        return f"{self.id} {self.name}"

class Brand(SQLModel, table=True):
    id: str = Field(default_factory=uuid.uuid4().hex(), primary_key=True)
    name: str = Field(max_length=100)
    category: str = Field(foreign_key=Category, ondelete='RESTRICT')
    is_active: bool = Field(default=True)
    created_on: str = Field(default_factory=timestamp())

    def __str__(self):
        return f"{self.id} {self.name}"

class Product(SQLModel, table=True):
    id: str = Field(default_factory=uuid.uuid4().hex(), primary_key=True)
    name: str = Field(max_length=100)
    is_active: bool = Field(default=True)
    created_on: str = Field(default_factory=timestamp())

    def __str__(self):
        return f"{self.id} {self.name}"

class ProductVariant(SQLModel, table=True):
    id: str = Field(default_factory=uuid.uuid4().hex(), primary_key=True)
    product: str = Field(foreign_key=Product, ondelete='RESTRICT')
    quantity: int = Field(min_items=1)
    buying_price: float = Field(max_digits=8, decimal_places=2)
    selling_price: float = Field(max_digits=8, decimal_places=2)
    description: str = Field(max_length=200)
    is_active: bool = Field(default=True)
    created_on: str = Field(default_factory=timestamp())

    def __str__(self):
        return f"{self.id} {self.product}"



