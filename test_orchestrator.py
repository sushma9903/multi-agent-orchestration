import asyncio
from orchestrator import run_orchestrator

if __name__ == "__main__":
    query=input("User Query: ")
    result=asyncio.run(run_orchestrator(query))
    print("\nFinal Answer:\n")
    print(result)