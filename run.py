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

