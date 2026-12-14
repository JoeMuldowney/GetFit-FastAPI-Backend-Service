from sqlalchemy.orm import Session
from getfit.model.foods.food_model import Foods
from getfit.model.foods.nutrient import Nutrients
from getfit.model.foods.food_nutrient import FoodNutrients
from getfit.dto.foodlapi import FoodCreate



class NutritionRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_food(self, food: FoodCreate, user_id: int) -> Foods:
        try:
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
            )

            self.db.add(food_record)
            self.db.flush()

            for nutrient in food.nutrition.nutrients:
                nutrient_record = FoodNutrients(
                    food_id=food_record.id,
                    nutrient_id=nutrient.nutrient_id,
                    amount=nutrient.amount,
                )

                self.db.add(nutrient_record)

            self.db.commit()
            self.db.refresh(food_record)

            return food_record

        except Exception:
            self.db.rollback()
            raise

    def get_all_nutrients(self):
        return (
            self.db.query(Nutrients)
            .order_by(Nutrients.category, Nutrients.name)
            .all()
        )
"""
    def get_food_by_id(self, food_id: int) -> Foods | None:
        return (
            self.db.query(Foods)
            .filter(Foods.id == food_id)
            .first()
        )

    def get_food_by_barcode(self, barcode: str) -> Foods | None:
        return (
            self.db.query(Foods)
            .filter(Foods.barcode == barcode)
            .first()
        )
"""