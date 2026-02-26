from fastapi import FastAPI
from app.students.router import router as students_router
from app.majors.router import router as majors_router

app = FastAPI()

@app.get("/")
async def home_page():
    return {"message": "Hello World1"}

app.include_router(students_router) 
app.include_router(majors_router)

