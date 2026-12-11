from repositories.guide_repository import GuideRepository


class GuideService:
    def __init__(self, session):
        self.repository = GuideRepository(session)

    def create_guide(self, data):
        return self.repository.create(
            full_name=data.full_name,
            city=data.city,
            contact_phone=data.contact_phone
        )

    def get_all_guides(self):
        return self.repository.get_all()

    def get_guide(self, guide_id):
        return self.repository.get_by_id(guide_id)

    def update_guide(self, guide_id, data):
        guide = self.repository.get_by_id(guide_id)

        if not guide:
            return None

        if data.full_name is not None:
            guide.full_name = data.full_name

        if data.city is not None:
            guide.city = data.city

        if data.contact_phone is not None:
            guide.contact_phone = data.contact_phone

        self.repository.session.commit()
        self.repository.session.refresh(guide)

        return guide

    def delete_guide(self, guide_id):
        guide = self.repository.get_by_id(guide_id)

        if not guide:
            return False

        self.repository.delete(guide_id)
        return True