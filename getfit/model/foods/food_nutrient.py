from sqlalchemy import Column, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship

from getfit.db.connection import Base


class FoodNutrients(Base):
    __tablename__ = "food_nutrients"

    id = Column(Integer, primary_key=True, index=True)

    food_id = Column(Integer, ForeignKey("food.id"), nullable=False)
    nutrient_id = Column(Integer, ForeignKey("nutrients.id"), nullable=False)

    amount = Column(Float, nullable=False)

    food = relationship(
        "Foods",
        back_populates="nutrients"
    )

    nutrient = relationship(
        "Nutrients",
        back_populates="foods"
    )





