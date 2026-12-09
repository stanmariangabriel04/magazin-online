"""Scheme Pydantic: definesc și VALIDEAZĂ datele care intră și ies din API."""
from pydantic import BaseModel, ConfigDict, EmailStr, Field


# ---------- Utilizatori ----------
class UserCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    password: str = Field(min_length=6, max_length=72)  # bcrypt acceptă max 72 de octeți


class UserOut(BaseModel):
    """Ce vede clientul API-ului despre un utilizator (fără parolă/hash)."""
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr
    role: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut


# ---------- Categorii ----------
class CategoryIn(BaseModel):
    name: str = Field(min_length=1, max_length=100)


class CategoryOut(CategoryIn):
    model_config = ConfigDict(from_attributes=True)

    id: int


# ---------- Produse ----------
class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    description: str = ""
    specifications: str = ""
    price: float = Field(gt=0)
    stock: int = Field(ge=0, default=0)
    supplier: str = ""
    delivery_method: str = ""
    category_id: int


class ProductUpdate(BaseModel):
    """Toate câmpurile sunt opționale: se modifică doar ce este trimis."""
    name: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None
    specifications: str | None = None
    price: float | None = Field(default=None, gt=0)
    stock: int | None = Field(default=None, ge=0)
    supplier: str | None = None
    delivery_method: str | None = None
    category_id: int | None = None


class ProductOut(ProductCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
