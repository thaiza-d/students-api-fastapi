from fastapi import APIRouter, HTTPException
from ..database import conn, cursor
from ..schemas import Student

router = APIRouter()

@router.get("/student")
def show():
    cursor.execute("select * from student")
    data = cursor.fetchall()
    return data

@router.post("/student")
def create(student: Student):
    cursor.execute("select * from student where name =? and course=? and age=?", (student.name, student.course, student.age))
    data = cursor.fetchone()
    if data:
        raise HTTPException(status_code=409, detail="Student already exists")
    cursor.execute("insert into student (name, course, age) values (?,?,?)", (student.name, student.course, student.age))
    conn.commit()
    return {"message": "Created"}

@router.get("/student/{id}")
def show_id(id:int):
    cursor.execute("select * from student where id = ?", (id,))
    data = cursor.fetchone()
    if not data:
        raise HTTPException(status_code=404, detail="Student not found")
    return data

@router.put("/student/{id}")
def modify(id:int, student: Student):
    cursor.execute("select * from student where name =? and course=? and age=?", (student.name, student.course, student.age))
    data = cursor.fetchone()
    if data and data[0] != id:
        raise HTTPException(status_code=409, detail="Student already exists")
    cursor.execute("update student set name=?, course=?, age=? where id=?", (student.name, student.course, student.age, id))
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    conn.commit()
    return {"message": "Updated"}

@router.delete("/student/{id}")
def delete_id(id:int):
    cursor.execute("delete from student where id =?", (id,))
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Student not found")
    conn.commit()
    return {"message": "Deleted"}