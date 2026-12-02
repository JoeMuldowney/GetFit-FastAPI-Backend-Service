from datetime import datetime, timezone

from getfit.dto.foodlapi import FoodCreate
from getfit.model.foods.food_model import Foods
from getfit.model.foods.food_nutrient import FoodNutrients
from getfit.repository.food_repo import FoodRepository


class FoodService:
    def __init__(self, repo: FoodRepository):
        self.repo = repo

    def add_food(self, food: FoodCreate, user_id: int):
        food_record = Foods(
            name=food.name,
            food_group=food.food_group,
            servings=food.serving_size,
            unit=food.serving_unit,
            calories=food.nutrition.calories,
            proteins=food.nutrition.protein,
            fats=food.nutrition.total_fat,
            carbohydrates=food.nutrition.carbohydrates,
            source=food.source,
            barcode=food.barcode,
            user_id=user_id,
            created_at=datetime.now(timezone.utc),
        )

        for nutrient in food.nutrition.nutrients:
            food_record.nutrients.append(
                FoodNutrients(
                    nutrient_id=nutrient.nutrient_id,
                    amount=nutrient.amount,
                )
            )

        return self.repo.create_food(food_record)