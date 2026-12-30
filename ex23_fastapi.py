# Lesson 23: FastAPI + uv (Python's Spring Boot + Maven/Gradle!)
#
# Install with uv (automatically updates pyproject.toml & uv.lock!):
#   uv add fastapi uvicorn httpx
#
# Run the live server with uv (no need to manually activate .venv!):
#   uv run uvicorn ex23_fastapi:app --reload
# Then open http://127.0.0.1:8000/docs to test your API in Swagger UI!
#
# (No hints — try from memory / your Lesson 23 notes!)

# TODO 1: Create the FastAPI app instance named `app`.
# Also create an in-memory store:
#   tasks: dict[int, dict] = {}
#   next_id = 1
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

tasks: dict[int, dict] = {}
next_id = 1


# TODO 2: Create a Pydantic model `TaskCreate`:
#   - `title`: str (min length 2)
#   - `done`: bool = False
class TaskCreate(BaseModel):
    title: str = Field(min_length=2)
    done: bool = False


# TODO 3: Create an async GET endpoint `/health` returning {"status": "ok"}.
@app.get("/health")
async def health():
    return {"status": "ok"}


# TODO 4: Create an async POST endpoint `/tasks` (status code 201):
#   - accepts a `TaskCreate` request body
#   - stores {"id": next_id, "title": task.title, "done": task.done} in `tasks`
#   - increments `next_id` (remember `global next_id` inside the function!)
#   - returns the created task dict


@app.post("/tasks", status_code=201)
async def create_task(task: TaskCreate):
    global next_id
    result = {"id": next_id, "title": task.title, "done": task.done}
    tasks[next_id] = result
    next_id += 1
    return result


# TODO 5: Create an async GET endpoint `/tasks` with an optional query param `done: bool | None = None`:
#   - if `done` is None, return all tasks as a list
#   - otherwise, return only tasks whose `"done"` matches `done`


@app.get("/tasks")
async def getTasks(done: bool | None = None):
    if done is None:
        return list(tasks.values())
    else:
        return [t for t in tasks.values() if t["done"] == done]


# TODO 6: Create an async GET endpoint `/tasks/{task_id}`:
#   - if `task_id` is not in `tasks`, raise HTTP 404 with detail "Task not found"
#   - otherwise, return that task
@app.get("/tasks/{task_id}")
async def getTask(task_id: int):
    if task_id in tasks:
        return tasks.get(task_id)
    else:
        raise HTTPException(status_code=404, detail="Task not Found")
