from typing import Literal
from pydantic import BaseModel
import uuid

class Task(BaseModel):
    task_id: str
    task_type: Literal["tool", "rag"]
    query: str

    @staticmethod
    def create(task_type: Literal["tool","rag"], query:str) -> "Task":
        return Task(
            task_id=str(uuid.uuid4()),
            task_type=task_type,
            query=query
        )
    
class TaskResult(BaseModel):
    task_id: str
    task_type: Literal["tool", "rag"]
    output: str