from fastapi import FastAPI
from pydantic import BaseModel,Field

app = FastAPI()

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

# Class Them Hoc Sinh
class CreateStudent(BaseModel):
    code:str
    name:str
    email:str
    age:int = Field(gt=0)

# API 1
@app.get('/students')
def get_students(
    keyword:str | None = None,
    min_age:int | None = None,
    max_age:int | None =None
):
    result = students

    if keyword is not None:
        result=[student for student in result if keyword.lower() in student["name"] or keyword.lower() in student["code "] or keyword.lower() in student["email"]]
    
    if min_age is not None:
        result =[student for student in result if student["age"] >= min_age]

    if max_age is not None:
        result=[student for student in result if student["age"] <= max_age]

    return result

# API 2
@app.get("/students/{student_id}")
def get_students_by_id(student_id):
    student_found = [student for student in students if str(student["id"]) == student_id]

    if not student_found:
        return{
            "detail":"Student not found"
        }
    
    return {
        "message":"Đã tìm thấy khóa học",
        "data":student_found[0]
    }

# API 3
@app.post("/students")
def create_student(n_student=CreateStudent):
    code_student=[student for student in students if student["code"].lower() == n_student.code.lower()]

    if code_student:
        return {"detail": "Mã sinh viên đã tồn tại"}
    
    new_id = max([student["id"] for student in students]) + 1 if students else 1 

    new_student={
        "id":new_id,
        "code":n_student.code,
        "name":n_student.name,
        "email":n_student.email,
        "age":n_student.age
    }

    students.append(new_student)

    return {
        "message":"Đã thêm thành công sinh viên",
        "data":new_student[0]
    }

# API 4
@app.put("/students/{student_id}")
def update_student(student_id,update_student:CreateStudent):
    found_id_student=[student for student in students if str(student["id"])== student_id]

    if not found_id_student:
        return {
            "detail":" Student not found"
        }

    code_student = [student for student in students if student["code"].lower() == update_student.code.lower() and str(student["id"]) == student_id]

    if code_student:
        return {"detail": "Mã sinh viên đã tồn tại"}
    
    target_student = found_id_student[0]
    target_student["code"] = update_student.code
    target_student["name"] = update_student.name
    target_student["duration"]=update_student.duration
    target_student["fee"]=update_student.fee

    return{
        "message":"Đã cập nhật thành công",
        "data":target_student
    }

@app.delete("/courses/{student_id}")
def del_courses(student_id):
    del_student = [student for student in students if str(student["id"])==student_id]

    if not del_student:
        return {"detail": "Course not found"}
    
    target_student = del_student[0]
    students.remove(target_student)
    return{
        "message":"Xóa thành công sản phẩm",
        "data":target_student
    }