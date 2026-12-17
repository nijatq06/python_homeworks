from fastapi import FastAPI, HTTPException  
app = FastAPI()

tasks = [
    {
        "id": 1,
        "title": "Learn FastAPI",
        "completed": False
    },
    {
        "id": 2,
        "title": "Practice Python",
        "completed": True
    },
    {
        "id": 3,
        "title": "Build a Backend Project",
        "completed": False
    }
]

@app.get("/")
def root():
    return {"message": "Welcome to Task Tracker API"}

@app.get("/tasks")
def get_tasks():
    return {
        "tasks": tasks,
        "total": len(tasks)
    }

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    
    raise HTTPException(
        status_code = 404,
        detail = "Task tapılmadı!"
    )
    
@app.get("/health")
def health_check():
    return{
        "status": "healthy",
        "message": "Task Tracker API is running!"
    }


@app.get("/about")
def about():
    return{
        "project": "Task Tracker API",
        "version": "1.0.0",
        "total_tasks": len(tasks)
    }
