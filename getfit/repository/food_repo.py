from sqlalchemy.orm import Session
from getfit.model.foods.food_model import Foods

class FoodRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_food(self, food: Foods) -> Foods:
        try:
            self.db.add(food)
            self.db.commit()
            self.db.refresh(food)
            return food
        except Exception:
            self.db.rollback()
            raise



