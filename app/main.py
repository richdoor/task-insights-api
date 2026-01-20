from fastapi import FastAPI
from .database import Base, engine
from .routers import users, tasks, insights

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task & Productivity Insights API")

app.include_router(users.router)
app.include_router(tasks.router)
app.include_router(insights.router)
