from getfit.repository.nutrition_repo import NutritionRepository
from getfit.dto.foodlapi import FoodCreate

class NutritionService:
    def __init__(self, repo: NutritionRepository):
        self.repo = repo

    def add_food(self, food: FoodCreate, user_id: int):
        if food.barcode:
            existing_food = self.repo.get_food_by_barcode(food.barcode)

            if existing_food:
                raise ValueError("Food with this barcode already exists")

        return self.repo.create_food(food, user_id)

    def get_all_nutrients(self):
        return self.repo.get_all_nutrients()