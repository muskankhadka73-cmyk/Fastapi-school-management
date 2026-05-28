from fastapi import APIRouter

# Create a router instance
router = APIRouter(
    prefix="/student",
    tags=["student"],
    responses={404: {"description": "Not found"}},
)


@router.get("/dashboard")
async def read_student_dashboard():
    return {"username": "student", "access": "full"}


@router.post("/dashboard")
async def create_student_dashboard():
    return {"message": "Student dashboard created successfully"}