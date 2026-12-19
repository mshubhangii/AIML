
## Part 3: Pydantic v2 Core, Defaults & Constraints — Steps 1 to 3

# Q5. Product Model, Lax Coercion, & Multi-Error Inspection (Easy — 8 Points — Step 1)

""" Create a Pydantic BaseModel named Product with fields:

product_id: int
name: str
price: float
in_stock: bool
Tasks:

1.Valid Coerced Path: Validate {"product_id": "50", "name": "Mechanical Keyboard", "price": "199.99", "in_stock": "yes"}, print the model,
 and print type(...) for all 4 attributes to prove coercion happened.
2.Broken Input Path (All-at-Once Errors): Inside try / except ValidationError as e:, test an invalid payload with at least
 3 simultaneous errors (for example: product_id=12.7 [lossy float], name=101 [int passed to str in v2], and missing price).
   Print e.error_count() and loop over e.errors() printing err["loc"], err["type"], and err["msg"].

"""

from pydantic import BaseModel,ValidationError

class Product(BaseModel):
    product_id:int
    name:str
    price:float
    in_stock:bool

## 1.
validate={
    "product_id":"50",
    "name":"Mechanical",
    "price":"199.99",
    "in_stock":"yes"

}
p1=Product(**validate)
print(p1)

print(type(p1.product_id))
print(type(p1.name))
print(type(p1.price))
print(type(p1.in_stock))

## 2.

in_validate={
    "product_id":12.7,
    "name":101,
    "price":199.9

}

try:
    p2=Product(**in_validate)

except ValidationError as e:
    print(f"Total number of error: {e.error_count()}")
    for err in e.errors():
        print(f"Fields : {err['loc']}  , Type : {err['type']} ,  Message: {err['msg']}")


print("-"*50)
"""
Q6. Required vs. Nullable vs. Optional, default_factory, & model_fields_set (Medium — 9 Points — Step 2)
Create an ML experiment tracking model ExperimentLog(BaseModel) with exact field rules:

run_id: auto-generated fresh UUID for every instance (Field(default_factory=...))
created_at: auto-generated fresh UTC datetime for every instance (Field(default_factory=...))
experiment_name: required, non-nullable str
parent_run_id: required key, nullable (str | None)
learning_rate: optional, non-nullable float defaulting to 0.001
notes: optional, nullable str | None = None
tags: fresh empty list[str] by default (Field(default_factory=list))
Tasks:

Create two separate instances:
log1 = ExperimentLog(experiment_name="baseline_v1", parent_run_id=None)
log2 = ExperimentLog(experiment_name="tuned_v2", parent_run_id="run-001", notes="Best run")
Assert/prove log1.run_id != log2.run_id and log1.tags is not log2.tags.
Print log1.model_fields_set and log2.model_fields_set — notice which fields appear and which defaults do not.
Test inside try / except ValidationError: omitting parent_run_id completely fails, and passing learning_rate=None fails.

"""


from pydantic import BaseModel, Field, ValidationError
from uuid import UUID, uuid4
from datetime import datetime, timezone

class ExperimentRun(BaseModel):
        run_id: UUID = Field(default_factory=uuid4)
        created_at:datetime=Field(default_factory=lambda:datetime.now(timezone.utc))
        experiment_name:str
        parent_run_id:str|None
        learning_rate:float=0.001
        notes:str|None=None
        tags: list[str] = Field(default_factory=list)



"""
Tasks:

1.Create two separate instances:
log1 = ExperimentLog(experiment_name="baseline_v1", parent_run_id=None)
log2 = ExperimentLog(experiment_name="tuned_v2", parent_run_id="run-001", notes="Best run")
"""

log1=ExperimentRun(experiment_name="baseline_v1",parent_run_id=None)

log2=ExperimentRun(experiment_name="tuned_v2",parent_run_id="run-001",notes="Best run")

print(log1)
print(log2)

print("-"*20)
# 2.Assert/prove log1.run_id != log2.run_id and log1.tags is not log2.tags.


print(log1.run_id !=log2.run_id)
print(log1.tags is not log2.tags)

print("-"*20)
# 3.Print log1.model_fields_set and log2.model_fields_set — notice which fields appear and which defaults do not.
print(log1.model_fields_set)
print(log2.model_fields_set)
print("-"*20)

## 4.Test inside try / except ValidationError: omitting parent_run_id completely fails, and passing learning_rate=None fails.
try:
    log3 = ExperimentRun(
        experiment_name="missing_parent"
    )

except ValidationError as e:
    print(e)

try:
     log4 = ExperimentRun(
          experiment_name="Invalid learning rate",
          parent_run_id=None,
          learning_rate=None
     )
except ValidationError as e1:
     print(e1)

print("-"*50)

# Q7. Numeric Constraints, Boundaries, & Blocking NaN/inf (Medium — 9 Points — Step 3)

"""
Create MLTrainingConfig(BaseModel) with:

epochs: int strictly >= 1 and <= 500
batch_size: int strictly > 0, <= 256, and a multiple of 8 (default 32)
learning_rate: float strictly > 0.0 and < 1.0, blocking NaN and inf (allow_inf_nan=False)
dropout: float >= 0.0 and <= 0.5, blocking NaN and inf (default 0.1)

"""


from pydantic import BaseModel,Field ,ValidationError
class MLTrainingConfig(BaseModel):
     epochs:int=Field(ge=1,le=500)
     batch_size:int=Field(default=32,gt=0,le=256,multiple_of=8)
     learning_rate:float=Field(gt=0.0,lt=1.0,allow_inf_nan=False)
     dropout:float=Field(default=0.1,ge=0.0,le=0.5,allow_inf_nan=False)

# 1.Verify boundary case epochs=1, learning_rate=0.001, dropout=0.0 passes.

m1=MLTrainingConfig(epochs=1,learning_rate=0.001,dropout=0.0)
print(m1)

# 2.Inside separate try / except ValidationError blocks (or a loop over bad cases), verify all 4 invalid inputs fail:
"""epochs=0
batch_size=15 (not a multiple of 8)
learning_rate=float("nan")
dropout=float("inf")
"""
try:
     m2=MLTrainingConfig(epochs=0,batch_size=15,learning_rate=None,dropout="inf")
     print(m2)
except ValidationError as e:
     print(f"Total number of error: {e.error_count()}")
     for err in e.errors():
             print(f"Fields : {err['loc']}  , Type : {err['type']} ,  Message: {err['msg']}")

print("-"*50)
# Q8. Reusable Annotated Types, StringConstraints, & List Element Bounds 

"""
Define 3 reusable Annotated custom types:
CleanName: stripped non-empty string with min_length=2 using StringConstraints.
CourseCode: stripped, auto-uppercased string matching 2–4 letters, a hyphen, and 3 digits (e.g., " ai-101 " → "AI-101").
 (Remember the StringConstraints execution order when writing your pattern!)
Probability: float between 0.0 and 1.0 inclusive, with allow_inf_nan=False.

"""


from typing import Annotated
from pydantic import BaseModel, StringConstraints, Field, ValidationError


CleanName = Annotated[str,StringConstraints(strip_whitespace=True, min_length=2)]
CourseCode = Annotated[str,StringConstraints(strip_whitespace=True,to_upper=True,pattern=r"^[A-Za-z]{2,4}-\d{3}$")]

Probability = Annotated[float,Field( ge=0.,le=1.0,allow_inf_nan=False)]

class Course(BaseModel):
    student_name: CleanName
    course_code: CourseCode
    probability: Probability


# Valid input
course = Course(
    student_name="  Raju  ",
    course_code=" ai-101 ",
    probability=0.95
)

print("Valid Course:")
print(course)


print(course.student_name)
print(course.course_code)
print(course.probability)


# Invalid input
try:
    course2 = Course(
        student_name=" A ",
        course_code="python101",
        probability=1.5
    )

except ValidationError as e:
     print(f"Total number of error: {e.error_count()}")
     for err in e.errors():
             print(f"Fields : {err['loc']}  , Type : {err['type']} ,  Message: {err['msg']}")
print("-"*20)
"""
Create EvalSubmission(BaseModel) using those custom types:
student_name: CleanName
course_code: CourseCode
scores: list[Probability] = Field(min_length=1, max_length=5)
embedding: list[float] = Field(min_length=3, max_length=3, repr=False)

"""
class EvalSubmission(BaseModel):
     student_name:CleanName
     course_code:CourseCode
     scores:list[Probability]=Field(min_length=1,max_length=5)
     embedding:list[float]=Field(min_length=3,max_length=3,repr=False)

e = EvalSubmission(
    student_name=" Raju ",
    course_code=" ai-101 ",
    scores=[0.85, 0.90, 0.95],
    embedding=[0.12, 0.25, 0.38]
)
print(e)
print(e.embedding)
print("-"*20)
"""
Valid Check: Create a submission with student_name="  ram patil  ", course_code="  ml-204 ", scores=[0.85, 0.92],
 embedding=[0.1, -0.4, 0.7]. Print the object and verify course_code == "ML-204" and embedding is hidden from print().

"""
e1=EvalSubmission(
     student_name="  raju reddy ",
     course_code= "  ml-204 ",
     scores=[0.85, 0.92],
     embedding=[0.1, -0.4,0.7]
)
print(e1)

print("-"*20)
"""
Negative Checks: Test via try / except ValidationError that:
student_name="   " (whitespace-only) is rejected.
scores=[0.8, 1.25] (element inside list > 1.0) is rejected, and print err["loc"] to show the exact failing list index.

"""
try:
     e2=EvalSubmission(
     student_name="    ",
     course_code= "  ml-204 ",
     scores=[0.8, 1.25],
     embedding=[0.1, -0.4,0.7]
)

except ValidationError as e:
     print(f"Total number of error: {e.error_count()}")
     for err in e.errors():
             print(f"Fields : {err['loc']}  , Type : {err['type']} ,  Message: {err['msg']}")