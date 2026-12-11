from fastapi import HTTPException
from app.services.guide_service import GuideService


class GuideController:
    def __init__(self, session):
        self.service = GuideService(session)

    def create(self, data):
        return self.service.create_guide(data)

    def get_all(self):
        return self.service.get_all_guides()

    def get_one(self, guide_id):
        guide = self.service.get_guide(guide_id)

        if not guide:
            raise HTTPException(
                status_code=404,
                detail="Гид не найден"
            )

        return guide

    def update(self, guide_id, data):
        guide = self.service.update_guide(guide_id, data)

        if not guide:
            raise HTTPException(
                status_code=404,
                detail="Гид не найден"
            )

        return guide

    def delete(self, guide_id):
        result = self.service.delete_guide(guide_id)

        if not result:
            raise HTTPException(
                status_code=404,
                detail="Гид не найден"
            )

        return {"message": "Гид успешно удален"}