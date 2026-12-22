from pymongo import MongoClient #MongoClient cls which provides evrything needed for mongo db
from fastapi import FastAPI
from pydantic import BaseModel
from bson import ObjectId

app = FastAPI()
client = MongoClient("mongodb://localhost:27017/")

db = client["student_db"]

student_collection = db["students"]

@app.get("/")
def home():
    return{
        "message" : "Mongodb is running"
    }
    

@app.get('/health')
def health():
    try:
        client.admin.command("ping")
        return{
            "message" : "Server Healthy!!mongo db connected"
        }
    except Exception as e:
        return{
            "message" : "Mongodb connection failed",
            "error" : str(e)
        }
 
def format_student(student): #helper func to send req and res... we need json in mongo
    return{
        "id" : str(student["_id"]),
        "name" : student["name"],
        "email" : student["email"],
        "course" : student["course"]
    }   
        
class Student(BaseModel):
    name : str
    email:str
    course:str

@app.post("/students")
def create_student(student : Student):
    student_data = student.model_dump() #converting data to dict
    result = student_collection.insert_one(student_data)
    
    return{
        "message" : "Student created successfully",
        "student" : str(result.inserted_id)
    }
    
@app.get('/students')
def get_student():
    students = student_collection.find()
    
    result =[]
    
    for student in students:
        result.append(format_student(student))
        
    return result

@app.get('/students/{student_id}')
def get_one_student(student_id :str):
    if not ObjectId.is_valid(student_id):
        raise HTTPException(
            status_code = 400,
            detail = "Invalid Student"
        )
        
    student = student_collection.find_one({"_id" : ObjectId(student_id)})
    

    if student is None:
        raise HTTPException(
            status_code = 404,
            detail = "Student not found"
        )
        
    return format_student(student)

@app.put("/students/{student_id}")
def update_student(student_id : str, student:Student):
    if not ObjectId.is_valid(student_id):
        raise HTTPException(
            status_code = 400,
            detail = "Invalid student Id"
        )       
        
    student_data = student.model_dump()
    
    result = student_collection.update_one(
        {"_id": ObjectId(student_id)},
        {"$set": student_data}
    )

    if result.matched_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student details updated successfully"
    }
    
class StudentUpdate(BaseModel):
    name:str | None = None
    email : str | None = None
    course : str | None = None
    
@app.patch("/students/{student_id}")
def patch_student(student_id: str, student: StudentUpdate):

    if not ObjectId.is_valid(student_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid student ID"
        )

    
    existing_student = student_collection.find_one({
        "_id": ObjectId(student_id)
    })

    if existing_student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

   
    if student.name is not None:
        student_collection.update_one(
            {"_id": ObjectId(student_id)},
            {"$set": {"name": student.name}}
        )

    if student.email is not None:
        student_collection.update_one(
            {"_id": ObjectId(student_id)},
            {"$set": {"email": student.email}}
        )

    if student.course is not None:
        student_collection.update_one(
            {"_id": ObjectId(student_id)},
            {"$set": {"course": student.course}}
        )

    return {
        "message": "Student details updated successfully"
    }



@app.delete("/students/{student_id}")
def delete_student(student_id: str):

    if not ObjectId.is_valid(student_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid student ID"
        )

    result = student_collection.delete_one({
        "_id": ObjectId(student_id)
    })

    if result.deleted_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully"
    }

