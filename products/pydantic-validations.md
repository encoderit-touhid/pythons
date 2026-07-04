# Pydantic Validations — Products API

## 1. Project Overview

A minimal FastAPI project managing products.

| File | Purpose |
|---|---|
| `products/main.py` | FastAPI app with 3 endpoints |
| `products/model.py` | Pydantic model + plain class |

**Models in this project:**

| Model | Inherits | Type |
|---|---|---|
| `Product` | `object` (plain class) | Not Pydantic |
| `ProductModel` | `BaseModel` | Pydantic (only validated model) |

---

## 2. Current Pydantic Model — `ProductModel`

Defined in `products/model.py`:

```python
from pydantic import BaseModel


class ProductModel(BaseModel):
    id: int
    name: str
    description: str
    price: float
    quantity: int
```

### Field Summary

| Field | Type | Required | Validations |
|---|---|---|---|
| `id` | `int` | Yes | None — bare type annotation only |
| `name` | `str` | Yes | None — bare type annotation only |
| `description` | `str` | Yes | None — bare type annotation only |
| `price` | `float` | Yes | None — bare type annotation only |
| `quantity` | `int` | Yes | None — bare type annotation only |

**What Pydantic *does* enforce:** Type coercion (e.g. `"42"` → `42` for `int`, `"10.5"` → `10.5` for `float`). If coercion fails, a `ValidationError` is raised.

**What is NOT enforced:** Range constraints, string length, regex, custom logic, defaults, optional fields.

---

## 3. Common CRUD Pydantic Validation Patterns (Examples)

Below are patterns you would typically add in a real CRUD API. These are **not** currently in the code — shown as reference.

### 3a. Field Constraints with `Field()`

```python
from pydantic import BaseModel, Field
from typing import Optional


class ProductModel(BaseModel):
    id: int = Field(gt=0, description="Product unique identifier")
    name: str = Field(
        min_length=1,
        max_length=100,
        pattern=r"^[A-Za-z0-9 .,'-]+$",
        description="Product name",
    )
    description: str = Field(
        max_length=500,
        default="",
        description="Product description",
    )
    price: float = Field(
        gt=0,
        le=1_000_000.00,
        decimal_places=2,
        description="Product price",
    )
    quantity: int = Field(
        ge=0,
        default=0,
        description="Stock quantity",
    )
```

| Constraint | Applies To | Effect |
|---|---|---|
| `gt=0` | `id`, `price` | Value must be **greater than** 0 |
| `ge=0` | `quantity` | Value must be **greater than or equal to** 0 |
| `le=1_000_000.00` | `price` | Value must be **less than or equal to** 1,000,000 |
| `min_length=1` | `name` | String must be at least 1 character |
| `max_length=100` | `name` | String must be at most 100 characters |
| `max_length=500` | `description` | String must be at most 500 characters |
| `pattern=r"^..."` | `name` | Must match the given regex |
| `default=0` | `quantity` | Default value if field is omitted |
| `default=""` | `description` | Empty string default |

### 3b. Custom Field Validators (`field_validator`)

Pydantic v2 style — runs after type coercion, before model construction.

```python
from pydantic import BaseModel, field_validator


class ProductModel(BaseModel):
    name: str

    @field_validator("name")
    @classmethod
    def capitalize_name(cls, v: str) -> str:
        """Auto-capitalize the first letter of each word."""
        return v.strip().title()

    @field_validator("price")
    @classmethod
    def round_price(cls, v: float) -> float:
        """Round price to 2 decimal places."""
        return round(v, 2)
```

| Validator | Field | Logic |
|---|---|---|
| `capitalize_name` | `name` | Strips whitespace, applies `str.title()` |
| `round_price` | `price` | Rounds to 2 decimal places |

### 3c. Model Validator (`model_validator`)

Cross-field validation — runs after all field validators.

```python
from pydantic import BaseModel, model_validator


class ProductModel(BaseModel):
    name: str
    price: float
    quantity: int

    @model_validator(mode="after")
    def ensure_name_has_price_meaning(self) -> "ProductModel":
        """If name contains 'PREMIUM', price must be >= 100."""
        if "PREMIUM" in self.name.upper() and self.price < 100:
            raise ValueError(
                "Premium products must have a price >= 100"
            )
        return self
```

### 3d. Optional Fields & Partial Updates (PATCH / PUT)

```python
from pydantic import BaseModel, Field
from typing import Optional


class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    price: Optional[float] = Field(None, gt=0, le=1_000_000.00)
    quantity: Optional[int] = Field(None, ge=0)
```

All fields are `Optional` with `None` default — only provided fields are updated.

### 3e. Create vs Response Schemas

```python
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ProductCreate(BaseModel):
    """Strict input validation for POST /products."""
    name: str = Field(..., min_length=1, max_length=100)
    description: str = Field("", max_length=500)
    price: float = Field(..., gt=0, le=1_000_000.00)
    quantity: int = Field(0, ge=0)


class ProductResponse(BaseModel):
    """Output schema — includes server-generated fields."""
    id: int
    name: str
    description: str
    price: float
    quantity: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
```

| Schema | Use | Key Features |
|---|---|---|
| `ProductCreate` | POST body | Required fields with full validation, defaults for optional fields |
| `ProductUpdate` | PATCH body | All fields Optional with `None` default |
| `ProductResponse` | Response | Includes server fields (id, timestamps), `from_attributes=True` |

### 3f. Configuration Options

```python
from pydantic import BaseModel


class ProductModel(BaseModel):
    name: str
    price: float

    model_config = {
        "extra": "forbid",
        "frozen": True,
        "str_strip_whitespace": True,
        "validate_default": True,
    }
```

| Config | Effect |
|---|---|
| `extra = "forbid"` | Raise error if extra fields are sent |
| `extra = "ignore"` | Silently drop extra fields (default) |
| `extra = "allow"` | Accept extra fields |
| `frozen = True` | Make model immutable (`__setattr__` raises error) |
| `str_strip_whitespace = True` | Auto-strip leading/trailing whitespace from strings |
| `validate_default = True` | Run validators even when using default values |

### 3g. Pydantic v1 Style (Legacy)

If you encounter older code:

```python
from pydantic import BaseModel, validator


class ProductModel(BaseModel):
    name: str

    @validator("name")
    def name_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError("Name must not be empty")
        return v.strip()
```

---

## 4. Common CRUD Endpoint Pattern

```python
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import Optional, List

app = FastAPI()

# --- Schemas ---

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: str = Field("", max_length=500)
    price: float = Field(..., gt=0, le=1_000_000.00)
    quantity: int = Field(0, ge=0)

class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    price: Optional[float] = Field(None, gt=0, le=1_000_000.00)
    quantity: Optional[int] = Field(None, ge=0)

class ProductResponse(BaseModel):
    id: int
    name: str
    description: str
    price: float
    quantity: int

    model_config = {"from_attributes": True}

# --- Endpoints ---

@app.post("/products", response_model=ProductResponse, status_code=201)
def create_product(product: ProductCreate):
    ...

@app.get("/products/{product_id}", response_model=ProductResponse)
def get_product(product_id: int = Field(..., gt=0)):
    ...

@app.patch("/products/{product_id}", response_model=ProductResponse)
def update_product(product_id: int, updates: ProductUpdate):
    ...

@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int = Field(..., gt=0)):
    ...
```

---

## 5. Bug Note — Current `main.py`

```python
# BOTH handlers share the same function name `get_product`
@app.get("/products/old")
def get_product():
    return list_product

@app.get("/products")
def get_product():
    return list_product_model
```

**Problem:** Python overwrites the first `get_product` with the second. Both `/products/old` and `/products` end up returning `list_product_model`.

**Fix:** Use unique function names:

```python
@app.get("/products/old")
def get_old_products():
    return list_product

@app.get("/products")
def get_products():
    return list_product_model
```
