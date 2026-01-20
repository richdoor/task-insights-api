# Task & Productivity Insights API

A FastAPI backend that allows users to manage tasks and receive
productivity insights such as completion rate and overdue tasks.

## Features
- JWT authentication
- CRUD task management
- Productivity analytics
- Unit tests with pytest

## Tech Stack
FastAPI, SQLAlchemy, SQLite, JWT, pytest

## Run Locally
pip install -r requirements.txt
uvicorn app.main:app --reload
