from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from getfit.db.connection import Base
from datetime import datetime, timezone

class Foods(Base):
    __tablename__ = "food"


    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    food_group = Column(String(100), nullable=True)

    servings = Column(Float, nullable=False)
    unit = Column(String(30), nullable=False)

    calories = Column(Float, nullable=True)
    proteins = Column(Float, nullable=True)
    fats = Column(Float, nullable=True)
    carbohydrates = Column(Float, nullable=True)

    source = Column(String(50), default="manual")
    barcode = Column(String(50), unique=True, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
    user_id = Column(Integer, ForeignKey("member.id"), nullable=True)

    nutrients = relationship(
        "FoodNutrients",
        back_populates="food",
        cascade="all, delete-orphan"
    )






