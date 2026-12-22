from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
import mysql.connector

app = FastAPI()

class StudentUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    course: str | None = None
    
@app.delete("/students/{student_id}")
def delete_student(student_id : int):
    connection = get_db_connection()
    cursor = connection.cursor()
    
    query = "Delete from students where id = %s"
    
    cursor.execute(query,(student_id,))
    
    connection.commit()
    
    delete_rows = cursor.rowcount
    
    cursor.close()
    connection.close()
    
    if delete_rows == 0:
        raise HTTPException(
            status_code=404,
            detail="student not found"
        )
    
    return{
        "message" : "Student deleted successfully"
    }



class Student(BaseModel):
    name : str
    email : str
    course : str
    
@app.post("/students" , status_code=201)
def create_student(student : Student): #obj : cls name
    
    connection = get_db_connection()
    cursor = connection.cursor()
    
    query = """
        Insert into students (name,email,course) values (%s,%s,%s)
    """
    
    values = (
        student.name,
        student.email,
        student.course,
    )
    
    cursor.execute(query , values)
    
    connection.commit()
    
    student_id = cursor.lastrowid
    cursor.close()
    connection.close()

    return{
        "message" : "Student Created Successfully",
        "student_id" : student_id
    }
    
    
@app.get("/students")
def get_student():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    
    query = "Select * from students"
    
    cursor.execute(query)
    
    students =cursor.fetchall()
    
    cursor.close()
    connection.close()
    
    
    return{
        "students" : students
    }
    
@app.get("/students/{student_id}")
def get_student(student_id : int):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    
    query = "select * from students where id = %s"
    
    cursor.execute(query,(student_id,))
    
    student = cursor.fetchone()
    cursor.close()
    connection.close()
    
    if student is None:
        raise HTTPException(
            status_code = 404 ,
            details = "Student not found",
        )
        
    return student

@app.put("/students/{student_id}")
def update_student(student_id : int,student : Student):
    connection = get_db_connection()
    cursor = connection.cursor()
    
    query = """
        update students set name = %s, email = %s, course = %s
        where id=%s
    """
    
    values =(
        student.name,
        student.email,
        student.course,
        student_id
    )
    
    cursor.execute(query,values)
    connection.commit()
    
    updated_rows = cursor.rowcount
    
    cursor.close()
    connection.close()

    if updated_rows == 0:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student updated successfully"
    }
    
@app.patch('/students/{student_id}')
def patch_student(student_id : int ,student : StudentUpdate):
    connection = get_db_connection()
    cursor = connection.cursor()
    
    cursor.execute(  #to cehck whether student exist
        "select * FROM students WHERE id = %s",
        (student_id,)
    )
    
    existing_student = cursor.fetchone()
    
    if existing_student is None:
        cursor.close()
        connection.close()

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    if student.name is not None: #update name if given
        cursor.execute(
            "UPDATE students SET name = %s WHERE id = %s",
            (student.name, student_id)
        )
        
    if student.email is not None: #update email
        cursor.execute(
            "UPDATE students SET email = %s WHERE id = %s",
            (student.email, student_id)
        )

    if student.course is not None:# Update course 
        cursor.execute(
            "UPDATE students SET course = %s WHERE id = %s",
            (student.course, student_id)
        )
        
    connection.commit()

    cursor.close()
    connection.close()

    return {
        "message": "Student details updated successfully"
    }
    
@app.get('/')
def home():
    return {"meesage" : "Welcome to fastAPI"}

@app.get('/health')
def health():
    try :
        connection = get_db_connection()
        
        if connection.is_connected():
            connection.close()
            
            return {"status" : "success" , "message" : "server is healthy, Sql Connected"}
        
    except mysql.connector.Error as error:
        return {
            "status" : "error",
            "message" : str(error)
        }

def get_db_connection():
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "@Root123",
        database = "FastAPI"
    )

    return connection



