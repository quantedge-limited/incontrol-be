from sqlmodel import SQLModel, Field
import uuid
from .admin import Package
from ..utils.helpers import timestamp

class Tenant(SQLModel, table=True):
    id: str = Field(default_factory=uuid.uuid4().hex() ,primary_key=True)
    name: str = Field(max_length=100)
    email: str = Field(unique=True, max_length=100)
    phone_number: str = Field(max_length=100, unique=True)
    password: str = Field()
    is_active: bool = Field(default=True)
    created_on: str = Field(default_factory=timestamp())

    def __str__(self):
        return f"{self.id} {self.name}"


class Subscription(SQLModel, table=True):
    id: str = Field(default_factory=uuid.uuid4().hex(), primary_key=True)
    tenant: str = Field(foreign_key=Tenant, ondelete='RESTRICT')
    package: str = Field(foreign_key=Package, ondelete='RESTRICT')
    is_paid: bool = Field(default=False)
    paid_on: str = Field(default_factory=timestamp())

    def __str__(self):
        return f"{self.package} {self.tenant} {self.is_paid}"