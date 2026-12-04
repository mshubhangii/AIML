

# before pydantic

class student:
    def __init__(self, name : str ,age:int,gpa:float):
        self.name =name
        self.age=age
        self.gpa=gpa

s= student(name =99 ,age="Twenty", gpa =False)
print(s.name , s.age, s.gpa)

print("-"*50)

## after pydantic

from pydantic import BaseModel

class Student(BaseModel):
    name:str
    age:int
    gpa:float

s1=Student(name="Raju",age=21,gpa=2.9)
print(s1)


#s2=Student(name=99,age="Twenty",gpa="excellent")
#print(s2)

print("-"*50) 


"""pydantic_core._pydantic_core.ValidationError: 3 validation errors for Student
name
Input should be a valid string [type=string_type, input_value=99, input_type=int]
For further information visit https://errors.pydantic.dev/2.14/v/string_type
age
Input should be a valid integer, unable to parse string as an integer [type=int_parsing, input_value='Twenty', input_type=str]
 For further information visit https://errors.pydantic.dev/2.14/v/int_parsing
 gpa
 Input should be a valid number, unable to parse string as a number [type=float_parsing, input_value='excellent', input_type=str]
For further information visit https://errors.pydantic.dev/2.14/v/float_parsing

"""
# Real world approach ,in API data will arrives in Dictionary format.
 
raw_data={
    "name":"sham",
    "age":20,
    "gpa":3.66

}

s2=Student(**raw_data)
print(s2)

print("-"*50)

raw_data1= {
    "name":"sham",
    "age":"21",
    "gpa":"21.7"


}
s3=Student(**raw_data1)
print(s3)
print(type(s3.name),(s3.age),(s3.gpa))

raw_data2= {
    "name":"sham",
    "age":"12.88",
    "gpa":"21.7"


}
#s3=Student(**raw_data2)
#print(s3)
#print(type(s3.name),(s3.age),(s3.gpa))

print("-"*50)
## ValidationError

from pydantic import ValidationError

raw_data3={
    "name":1234,
    "age":"Twenty"
}
try:
    s4=Student(**raw_data3)

except ValidationError as e:
    print(f"Total number of errors found:{e.error_count()}")
    for err in e.errors():
        print(f"Fields:{err['loc']},Type :{err['type']},Message:{err['msg']}")

print("-"*50)

from pydantic import BaseModel,ValidationError

class Product(BaseModel):
    product_id:int
    name:str

# Required and Non nullable
# what happens when value is not provided in dict

value={
    "product_id":"50"

}
try:
    p1=Product(**value)
except ValidationError as e:
        print(f"Total number of errors found:{e.error_count()}")

        for err in e.errors():
             print(f"Fields :{err['loc']},Type:{err['type']},Message:{err['msg']}")

print("-"*50)
# what happens when value is not provided in dict

value={
    "product_id":"50",
    "name": None

}
try:
    p1=Product(**value)
except ValidationError as e:
        print(f"Total number of errors found:{e.error_count()}")

        for err in e.errors():
             print(f"Fields :{err['loc']},Type:{err['type']},Message:{err['msg']}")
print("-"*50)

# Required and nullable

from pydantic import BaseModel ,ValidationError

class Product(BaseModel):
     product_id:int
     name: str| None
value={
     "product_id":"80"

}

try:
     p1=Product(**value)
except ValidationError as e:
             print(f"Total number of errors found:{e.error_count()}")
             for err in e.errors():
                print(f"Fields :{err['loc']},Type:{err['type']},Message:{err['msg']}")


print("-"*50)

value={
     "product_id":"60",
     "name":None
}

try:
     p1=Product(**value)
     print(p1)

except ValidationError as e:
    print(f"Total number of errors found:{e.error_count()}")
    for err in e.errors():
      print(f"Fields :{err['loc']},Type:{err['type']},Message:{err['msg']}")
    
     

print("-"*20)

