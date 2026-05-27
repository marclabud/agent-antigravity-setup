from pydantic import BaseModel, Field
from typing import Literal, List

class IngredientCreate(BaseModel):
    name: str = Field(..., description="The name of the ingredient.")
    quantity: float = Field(..., description="The amount of the ingredient.")
    unit: Literal["g", "kg", "ml", "l", "piece"] = Field(..., description="The unit of measurement.")
    expiresAt: str = Field(..., description="The expiration date in YYYY-MM-DD format.")

class Ingredient(IngredientCreate):
    id: str = Field(..., description="The unique identifier for the ingredient.")
    createdAt: str = Field(..., description="The ISO timestamp of creation.")

class Recipe(BaseModel):
    title: str = Field(..., description="The title of the recipe.")
    matchScore: float = Field(..., description="Decimal between 0.0 and 1.0 indicating match percentage.")
    foodWastePriorityReason: str = Field(..., description="AI insight explaining why this helps prevent food waste.")
    estimatedTimeMinutes: int = Field(..., description="Estimated time in minutes.")
    usedIngredients: List[str] = Field(..., description="List of provided ingredients that are used.")
    missingRequiredIngredients: List[str] = Field(..., description="List of additionally required ingredients.")
    optionalIngredients: List[str] = Field(..., description="List of optional ingredients.")
    steps: List[str] = Field(..., description="Step-by-step cooking instructions.")
    explanation: str = Field(..., description="Professional explanation from the agent for this recipe.")

class RecipeResponse(BaseModel):
    recipes: List[Recipe] = Field(..., description="Exactly 3 creative and practical recipe suggestions.")

class GenerateRecipeRequest(BaseModel):
    ingredient_ids: List[str] = Field(..., description="List of ingredient IDs to use for generation.")
