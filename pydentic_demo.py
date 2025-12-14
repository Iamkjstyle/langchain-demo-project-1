from pydantic import BaseModel,EmailStr,Field
class student(BaseModel):
    name: str
    email:EmailStr
    cgpa:float=Field(gt=0,lt=10)

new_student ={"name":"Kishan","email":"rockkishan111@gmail.com","cgpa":9}
Student=student(**new_student)
print(Student)