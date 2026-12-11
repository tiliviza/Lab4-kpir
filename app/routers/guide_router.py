from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import SessionLocal
from app.schemas.guide import GuideCreate, GuideUpdate, GuideResponse
from app.controllers.guide_controller import GuideController

router = APIRouter(prefix="/api/guides", tags=["Гиды"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=GuideResponse, status_code=201)
def create_guide(data: GuideCreate, db: Session = Depends(get_db)):
    controller = GuideController(db)
    return controller.create(data)


@router.get("/", response_model=list[GuideResponse])
def get_guides(db: Session = Depends(get_db)):
    controller = GuideController(db)
    return controller.get_all()


@router.get("/{guide_id}", response_model=GuideResponse)
def get_guide(guide_id: int, db: Session = Depends(get_db)):
    controller = GuideController(db)
    return controller.get_one(guide_id)


@router.put("/{guide_id}", response_model=GuideResponse)
def update_guide(
    guide_id: int,
    data: GuideUpdate,
    db: Session = Depends(get_db)
):
    controller = GuideController(db)
    return controller.update(guide_id, data)


@router.delete("/{guide_id}")
def delete_guide(guide_id: int, db: Session = Depends(get_db)):
    controller = GuideController(db)
    return controller.delete(guide_id)