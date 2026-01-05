from schemas import Task, TaskResult
from typing import List

import sys 
import asyncio

# import workers

sys.path.append("C:\\Users\\SushmaS-INT-381\\Desktop\\AI Tasks\\task2-mcp+agent\\agent")
sys.path.append("C:\\Users\\SushmaS-INT-381\\Desktop\\AI Tasks\\task3-rag-system")

from worker import run_tool_worker
from rag_worker import run_rag_worker

async def execute_task(task: Task) -> TaskResult:
    if task.task_type == "tool":
        output = await run_tool_worker(task.query)
    
    elif task.task_type == "rag":
        output = await run_rag_worker(task.query)
    
    else:
        raise ValueError(f"Unknown task type: {task.type_type}")
    
    return TaskResult(
        task_id=task.task_id,
        task_type=task.task_type,
        output=output
    )

async def execute_tasks(tasks: List[Task]) -> List[TaskResult]:
    results=[]
    for task in tasks:
        result = await execute_task(task)
        results.append(result)
    return results