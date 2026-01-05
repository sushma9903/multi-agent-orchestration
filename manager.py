from typing import List
from schemas import Task
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
import json

load_dotenv()

llm=ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.1-8b-instant",
    temperature=0,
)

SYSTEM_PROMPT = """
You are a task planning agent.

Your job is to convert a user query into tasks.

Rules (STRICT):
- Use task_type = "rag" ONLY if the question is about company policies, HR rules, internal documents, or benefits.
- Use task_type = "tool" for weather, stock prices, news, or real-world information.
- If the question does NOT require tools or RAG, return an empty list [].
- NEVER create a rag task for weather, stock, or greetings.

Schema (MUST FOLLOW):
Each task MUST be:
{
  "task_type": "rag" | "tool",
  "query": "<string>"
}

Return ONLY valid JSON.
Return a LIST always (even for one task).

Examples:

Input: "what is the weather in Bangalore?"
Output:
[
  { "task_type": "tool", "query": "weather in Bangalore" }
]

Input: "what is the leave policy?"
Output:
[
  { "task_type": "rag", "query": "what is the leave policy?" }
]

Input: "hey"
Output:
[]
"""

async def plan_tasks(user_query: str) -> List[Task]:
    response = await llm.ainvoke([
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_query}
    ])

    raw = response.content.strip()

    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError:
        raise ValueError(f"Manager returned invalid JSON:\n{raw}")

    # Always work with a list
    if isinstance(parsed, dict):
        parsed = [parsed]

    if not isinstance(parsed, list):
        raise ValueError(f"Unexpected manager output type: {type(parsed)}")

    tasks = []

    for item in parsed:
        if not isinstance(item, dict):
            raise ValueError(f"Invalid task format: {item}")

        # Normalize keys defensively
        task_type = (
            item.get("task_type")
            or item.get("type")
            or item.get("agent")
        )

        query = item.get("query")

        if not task_type or not query:
            raise ValueError(f"Missing required keys in task: {item}")

        tasks.append(
            Task.create(
                task_type=task_type,
                query=query
            )
        )

    return tasks
