from fastapi import FastAPI
from data import students_data
from schema import Student_model

app = FastAPI()


# GET - Default endpoint

@app.get("/")
def default():
    return {"msg": "server is running!!"}


# GET - Display all students

@app.get("/students")
def all_students():
    return {"data": students_data}


# POST - Add a new student

@app.post("/add_student/")
def add_student(stu_data: Student_model):

    student = stu_data.model_dump()

    students_data.append(student)

    return {"new_data": student}


# DELETE - Delete a student

@app.delete("/delete_student/{id}")
def delete_stu(id: int):

    for stu in students_data:

        if stu["id"] == id:

            students_data.remove(stu)

            return {"msg": "student deleted!!"}

    return {"msg": "student not found!!"}


# PATCH - Update student

@app.patch("/update_student/")
def update_stu(new_data: Student_model):

    new_data = new_data.model_dump()

    for stu in students_data:

        if stu["id"] == new_data["id"]:

            stu["name"] = new_data["name"]

            return {"msg": "student updated!!"}

    return {"msg": "student not found!!"}