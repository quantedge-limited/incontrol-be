from sqlmodel import SQLModel, Field
import uuid
from ..utils.helpers import timestamp

class Package(SQLModel, table=True):
    id: str = Field(default_factory=uuid.uuid4().hex(), primary_key=True)
    name: str = Field(unique=True, max_length=100)
    amount: float = Field(max_digits=8, decimal_places=2)
    is_active: bool = Field(default=True)
    created_on: str = Field(default_factory=timestamp())

    def __str__(self):
        f"{self.id} {self.name}"
