from manager import plan_tasks
from router import execute_tasks
from schemas import TaskResult
from typing import List

async def run_orchestrator(user_query: str) -> str:
    # Step 1: Manager plans
    tasks=await plan_tasks(user_query)

    if not tasks:
        return "Hello! I can help with company policies or live information like weather, stock, search. Try something specific."

    # Step 2: Worker execute
    results: List[TaskResult]=await execute_tasks(tasks)

    # Step 3: Final synthesis 
    final_answer=[]

    for result in results:
        if result.task_type=="rag":
            final_answer.append(f"Policy Information: \n{result.output}")
        elif result.task_type=="tool":
            final_answer.append(f"Live Data:\n{result.output}")

    return  "\n\n".join(final_answer)

