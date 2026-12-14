from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from getfit.db.connection import Base


class Nutrients(Base):
    __tablename__ = "nutrients"

    id = Column(Integer, primary_key=True, index=True)
    key = Column(String(100), unique=True, nullable=False)
    name = Column(String(100), nullable=False)
    unit = Column(String(30), nullable=False)
    category = Column(String(100), nullable=False)
    basis_unit = Column(String(100), nullable=False)

    foods = relationship(
        "FoodNutrients",
        back_populates="nutrient"
    )
