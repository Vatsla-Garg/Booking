from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(
    prefix="/manager",
    tags=["manager"],
)

class ManagerModel(BaseModel):
    name: str
    email: str
    phone: str
    address: str
    password: str
    age: int

@router.post('', summary="Mangager creation")
def create_manager(manager: ManagerModel):
    return manager
