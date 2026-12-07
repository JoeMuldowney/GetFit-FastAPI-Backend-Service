from pydantic import BaseModel, Field
from typing import Optional


class NutrientInput(BaseModel):
    nutrient_id: int
    amount: float


class FoodNutrition(BaseModel):
    calories: Optional[float] = None
    protein: Optional[float] = None
    carbohydrates: Optional[float] = None
    total_fat: Optional[float] = None
    nutrients: list[NutrientInput] = Field(default_factory=list)


class FoodCreate(BaseModel):
    name: str
    food_group: Optional[str] = None
    serving_size: float
    serving_unit: str
    nutrition: FoodNutrition
    source: str = "manual"
    barcode: Optional[str] = None