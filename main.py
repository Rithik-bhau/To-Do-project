from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel
from typing import Optional, List
import mysql.connector
from datetime import datetime

app = FastAPI()
templates = Jinja2Templates(directory="templates")

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "@rithik9877",
    "database": "todo_db",
    "autocommit": False
}


def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)


def row_to_dict(row: dict) -> dict:
    return {
        "id": row["id"],
        "description": row["description"],
        "due_date": row["due_date"].strftime("%Y-%m-%d %H:%M:%S") if row["due_date"] else None,
        "completed": bool(row["completed"]),
        "priority": row["priority"],
        "created_at": row["created_at"].strftime("%Y-%m-%d %H:%M:%S") if row["created_at"] else None,
        "updated_at": row["updated_at"].strftime("%Y-%m-%d %H:%M:%S") if row["updated_at"] else None,
    }


class TaskCreate(BaseModel):
    description: str
    due_date: Optional[datetime] = None
    completed: Optional[bool] = False
    priority: Optional[str] = "medium"


@app.get("/", response_class=HTMLResponse)
def read_index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/api/tasks", response_class=JSONResponse)
def api_create_task(task: TaskCreate):
    conn = get_db_connection()
    cursor = conn.cursor()
    sql = "INSERT INTO tasks (description, due_date, completed, priority)VALUES (%s, %s, %s, %s)"
    due_val = None
    if task.due_date:
        due_val = task.due_date.strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute(sql, (task.description, due_val,
                   int(task.completed), task.priority))
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return JSONResponse(content={"id": new_id, "message": "Task created"})


@app.get("/api/tasks/{task_id}", response_class=JSONResponse)
def api_get_task(task_id: int):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tasks WHERE id = %s", (task_id,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="Task not found")
    return JSONResponse(content=jsonable_encoder(row_to_dict(row)))
