# Pydantic

In modern Python development, data validation and parsing are essential components of building robust and
reliable applications. Whether we're developing APIs, working with configuration files, or handling data from
various sources, ensuring that our data is correctly validated and parsed is crucial. This is where Pydantic comes
into play.

Pydantic is a data validation and settings management library that leverages Python's type annotations to provide
powerful and easy-to-use tools for ensuring our data is in the correct format. In this article, we will learn about
Pydantic, its key features, and core concepts, and see practical examples.

## What is Pydantic?
Pydantic is a Python library that helps us in defining and validating data models easily.
When we build applications, that handle user input or data from various sources,
it is important to make sure that the data is valid and consistent.
If we do not do proper validation then we might get errors or unexpected behavior in our application.
Pydantic makes this process easy by allowing us to define our data structure using Python classes and automatically
validating the data against these structures.

## Key Features of Pydantic
* **Type Validation:** Automatically validates data based on type annotations.
* **Data Parsing:** Converts input data into Python objects with the correct types.
* **Error Handling:** Provides clear and detailed error messages for invalid data.
* **Field Validators:** Allows custom validation logic with the @field_validator decorator.
* **Performance:** Pydantic is optimized for speed and supports optional Cython extensions for even faster performance.
* **Integration:** Easily integrates with popular frameworks like FastAPI, Django, Flask and ORMs like SQLAlchemy.

## Why Pydantic is Used

* **Data Validation:** Pydantic allows the definition of data models using Python classes and type hints. When data is ingested (e.g., from an API request, a database, or user input), Pydantic automatically validates it against the defined schema, ensuring that values conform to the expected types and any specified constraints (e.g., email format, minimum length, specific value ranges). This helps prevent errors and unexpected behavior in applications.
* **Serialization and Deserialization:** Pydantic facilitates the conversion of data between Python objects and other formats, such as JSON or dictionaries. It can automatically serialize Pydantic models into these formats and deserialize them back into validated Python objects, simplifying data handling in APIs and other data-driven applications.
* **Settings Management:** Pydantic is also used for managing application settings and configurations. By defining settings as Pydantic models, developers can ensure that configuration values are correctly typed and validated, making it easier to manage and maintain application settings.
* **Improved Code Robustness and Reliability:** By validating data at the point of entry, Pydantic helps catch errors early in the development cycle, reducing the likelihood of runtime exceptions and improving the overall reliability of the codebase.
* **Integration with Frameworks:** Pydantic integrates seamlessly with popular Python web frameworks like FastAPI, where it forms the backbone of request body validation and response serialization, making API development more efficient and secure.
* **Readability and Maintainability:** Using Pydantic models with type hints makes data structures explicit and self-documenting, enhancing code readability and making it easier for developers to understand and maintain the codebase.

## 1) Field validators (@field_validator)

**What:** a function that runs while validating a single field (or a set of fields) — used to coerce/normalize/validate individual field values.

**Why:** you want to:

* normalize inputs (trim strings, title-case city names),

* coerce formats (accept "10,000" → 10000),

* validate that a value meets constraints not expressible with type annotations alone.

**How it works (v2):**

* Use @field_validator("field_name") on a @classmethod.

* Can run pre (before type parsing) or post (after parsing) with mode="before" / mode="after".

* Can validate multiple fields at once by passing a list of names.

**Example:**
```
from pydantic import BaseModel, Field, field_validator

class User(BaseModel):
    name: str
    email: str
    age: int

    @field_validator('name')
    @classmethod
    def strip_name(cls, v: str) -> str:
        return v.strip().title()

    @field_validator('email', mode='before')
    @classmethod
    def lower_email(cls, v):
        return v.strip().lower()
```

**Notes & gotchas:**

* mode='before' sees the raw input (good for string parsing); mode='after' sees the post-parsed value.

* If validation needs other fields’ values, prefer model_validator (see below) because field validators only see the field(s) they target (unless you validate multiple fields together).

* v1 equivalent: @validator('field') with pre=True/False.

## 2) Computed fields (@computed_field)

**What:** fields derived from other fields, defined as methods/properties on the model but exposed as model attributes and included in serialization by default.

**Why:** to keep derived/calculated values in the model (e.g., bmi, age_group) without storing them in input data.

**How it works (v2):**

* Mark a @property with @computed_field (import from pydantic).

* It can be included in model_dump() and treated like a normal field in the validated model.

* You can control whether it appears in dumps and how it behaves via parameters (like repr/json etc).

**Example:**
```
from pydantic import BaseModel, computed_field

class Person(BaseModel):
    height_m: float
    weight_kg: float

    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight_kg / (self.height_m ** 2)

>>> p = Person(height_m=1.75, weight_kg=72)
>>> p.bmi
23.510204081632653
>>> p.model_dump()  # includes 'bmi' by default
{'height_m': 1.75, 'weight_kg': 72.0, 'bmi': 23.510204081632653}
```

**Notes & gotchas:**

* Computed fields are read-only on the model (you don’t pass them in input).

* They are re-computed each time you access them.

* If a computed field depends on expensive computation, avoid including it in heavy serializations (use model_dump(exclude={'bmi'})).

* v1: No built-in @computed_field; people used @property and custom dict() overrides.

## 3) Model validators (@model_validator)

**What:** validate or transform the whole model after (or before) field-level validation. Think of it as a hook for cross-field checks or to create derived state that requires multiple fields.

**Why:** when validation logic needs access to multiple fields at once (e.g., start_date <= end_date, or compute a field that depends on many inputs).

**How (v2):**

* Use @model_validator(mode='before') to run on raw input (before fields parsed).

* Use @model_validator(mode='after') to run after fields parsed/validated.

* Return the model or dict (for after) — or transformed values.

**Example:**
```
from pydantic import BaseModel, model_validator

class RangeModel(BaseModel):
    start: int
    end: int

    @model_validator(mode='after')
    def check_range(self):
        if self.start > self.end:
            raise ValueError("start must be <= end")
        return self
```

**Cross-field transformation example:** build a canonical address:
```
class Address(BaseModel):
    street: str
    city: str
    zipcode: str
    full: str | None = None

    @model_validator(mode='after')
    def build_full(self):
        self.full = f"{self.street}, {self.city} - {self.zipcode}"
        return self
```

**Notes & gotchas:**

* Use mode='before' when you need to normalize raw input across fields; use mode='after' to check semantics post-parsing.

* @model_validator can return dict, model, or raise ValueError / TypeError / pydantic.ValidationError.

* v1 equivalent: @root_validator(pre=True/False).

## 4) Nested models

**What:** models used as field types inside other models — enables composition, strong typing, and recursive structures.

**Why:** to represent structured data cleanly (e.g., user has address: Address, or order has a list of LineItem).

**How:**

Define sub-models as BaseModel classes and use them as types in parent model fields.

Pydantic will validate nested data recursively.

**Example:**
```
from pydantic import BaseModel

class Address(BaseModel):
    street: str
    city: str
    pin: str

class User(BaseModel):
    name: str
    address: Address
    tags: list[str]

# Input as dict; Pydantic builds Address automatically
payload = {
    "name": "Asha",
    "address": {"street": "MG Road", "city": "Bengaluru", "pin": "560001"},
    "tags": ["premium", "newsletter"]
}
user = User(**payload)
user.address.city  # 'Bengaluru'
```

**Lists / dicts of nested models:** work too:
```
class Order(BaseModel):
    items: list[LineItem]
```

**Recursive and forward refs:** use from __future__ import annotations or Annotated / ForwardRef for truly recursive types (e.g., tree structures).

**Why this is powerful:**

* You get localized validation, reusability, and clean serialization where nested objects are serialized into nested dicts automatically.

## 5) Serialization (dumping to dict / JSON)

Pydantic v2 provides flexible serialization controls. Main helpers:

* model_dump() → returns Python dict.

* model_dump_json() → returns JSON string.

* Options: by_alias, exclude, include, exclude_unset, exclude_defaults, exclude_none, mode="json" etc.

**Common usage & examples:**
```
m = User(...)  # some model instance

# default:
m.model_dump()
# include computed fields by default (unless configured otherwise)

# exclude certain fields:
m.model_dump(exclude={'ssn'})

# export only explicitly set fields:
m.model_dump(exclude_unset=True)

# JSON string:
m.model_dump_json()
```

**Selective serialization example (exclude computed fields):**
```
m.model_dump(exclude={'bmi'})
```

**Aliases & field names:**

You can define a field alias (different name in external API) with Field(..., alias='income') and then model_dump(by_alias=True) will use aliases.

**Example with alias:**
```
class User(BaseModel):
    annual_income: float = Field(..., alias='income_lpa')

u = User(income_lpa=10.0)  # or User(income=10.0) if allow_population_by_field_name
u.model_dump(by_alias=True)  # {'income_lpa': 10.0}
```

**Output tuning:**

* exclude_unset=True → useful to persist only values the user provided (patch requests).
* exclude_none=True → omit None values in JSON.
* indent parameter available for nicer JSON strings.

exclude_none=True → omit None values in JSON.

indent parameter available for nicer JSON strings.
