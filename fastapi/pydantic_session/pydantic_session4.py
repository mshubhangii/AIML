# Literal

from typing import Literal
from pydantic import BaseModel ,ValidationError

class Student(BaseModel):
    name: str
    mode: Literal["Offline","Online"]

s1 =Student(name="Ram",mode="Online")
print(s1)

try:
    Student(name="Ram",mode="xyz")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc']," --> ",err['msg'])

print("-"*50)

from enum import StrEnum
from pydantic import BaseModel, ValidationError

class FeesStatus(StrEnum):
    PENDING="pending"
    PAID="paid"
    FAILED="failed"

class StudentBWT(BaseModel):
    name:str
    status: FeesStatus

f1=StudentBWT(name="Ram",status=FeesStatus.PAID)
print(f1)

f2=StudentBWT(name="Raju",status="pending")
print(f2)
print(f1.status.value)

# Invalid scenario

try:
    StudentBWT(name="Ram",status="xyz")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc']," --> ",err['msg'])

print("-"*50)

## UUID Validation

from pydantic import BaseModel,ValidationError
from uuid import UUID

class User(BaseModel):
    id :UUID
    name:str

u= User(id="d15782d9-3d8f-4624-a88b-c8e836569df8",name="Raju")
print(u)

# Invalid scenario
try:
    User(name="raju",id="xyz")
except ValidationError as e:
    print(e.error_count())
    for err in  e.errors():
        print(err['loc']," --> ",err['msg'])

## Date validation

from pydantic import BaseModel ,ValidationError,PastDate
from datetime import date
class Person(BaseModel):
    name:str
    dob:PastDate

p=Person(name="Raju",dob="2000-10-20")
print(p)

# Invalid scenario

try:
    Person(name="Raju",dob="2100-10-20")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],"-->",err['msg'])


## AwareDatetime validation

from pydantic import BaseModel,ValidationError,AwareDatetime

class LoginEvent(BaseModel):
    user :str
    login_time: AwareDatetime

# Valid

l=LoginEvent(user="Raju",login_time="2026-11-12T18:00:00+05:30")
print(l)


l=LoginEvent(user="Raju",login_time="2026-11-12T18:00:00Z")

print(l)

# Invalid scenario

try:
    LoginEvent(user="Raju",login_time="2026-11-12T18:00:00")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],"-->",err['msg'])
    

print("-"*50)



## Secrestr

from pydantic import BaseModel,ValidationError,SecretStr

class Applogin(BaseModel):
    username:str
    password: SecretStr

login =Applogin(username="bwtuser",password="my_password")
print(login)

print(login.password.get_secret_value())

print("-"*50)

# HttpUrl

from pydantic import BaseModel,ValidationError,HttpUrl

class Website(BaseModel):
    name:str
    url:HttpUrl

w=Website(name="google",url="https://www.google.com")
print(w)

# Invalid scenario

try:
    Website(name="google",url="googm")
except ValidationError as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],"-->",err['msg'])

print("-"*50)

# EmailStr
from pydantic import BaseModel ,ValidationError,EmailStr

class Contact(BaseModel):
    name:str
    email: EmailStr

c1=Contact(name="shubhangi",email="shubhangi@gmail.com")
print(c1)

# Invalid scenario
try:
    Contact(name="shubhangi",email="r.com")

except ValidationError  as e:
    print(e.error_count())
    for err in e.errors():
        print(err['loc'],"-->",err['msg'])

print("-"*50)


from pathlib import Path
from pydantic import BaseModel

class DataLoader(BaseModel):
    file: Path

l = DataLoader(
    file=Path("C:/AIML_SESSIONS/fastapi/pydantic_session4.py")
)

print(l)
print(type(l.file))


print("-"*50)

# ByteSize

from pydantic import BaseModel,ValidationError,ByteSize

class SeverConfig(BaseModel):
    ram:ByteSize

s=SeverConfig(ram="5GB")
print(s)
print(s.ram.human_readable())

print("-"*50)

# Json

from pydantic import BaseModel, ValidationError , Json

class Config(BaseModel):
    settings: Json[dict[str, int]]

val = '{"age":10, "class":12}'

c = Config(settings=val)
print(c)