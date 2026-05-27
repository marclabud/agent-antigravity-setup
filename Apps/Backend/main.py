from fastapi import FastAPI, HTTPException, Path
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os
from typing import List
from datetime import datetime

load_dotenv()

from agent_service import run_cook_agent
from models import Ingredient, IngredientCreate, RecipeResponse, GenerateRecipeRequest
import database

app = FastAPI(
    title="NoFoodWaste Backend",
    description="FastAPI Backend for NoFoodWaste with Google ADK 2.0.",
    version="1.0.0",
)

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Adjust for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    print("Initializing Database...")
    database.init_db()

@app.get("/")
async def root():
    return {
        "message": "Welcome to the NoFoodWaste FastAPI Backend!",
        "docs_url": "/docs"
    }

@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }

# --- Ingredients CRUD ---

@app.get("/ingredients", response_model=List[Ingredient])
async def get_ingredients():
    return database.get_all_ingredients()

@app.post("/ingredients", response_model=Ingredient)
async def create_ingredient(ingredient: IngredientCreate):
    return database.add_ingredient(ingredient)

@app.put("/ingredients/{id}", response_model=Ingredient)
async def update_ingredient(id: str = Path(...), ingredient: IngredientCreate = None):
    updated = database.update_ingredient(id, ingredient)
    if not updated:
        raise HTTPException(status_code=404, detail="Ingredient not found")
    return updated

@app.delete("/ingredients/{id}")
async def delete_ingredient(id: str = Path(...)):
    deleted = database.delete_ingredient(id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Ingredient not found")
    return {"message": "Ingredient deleted"}


# --- Recipes Inference ---

@app.post("/recipes/generate", response_model=RecipeResponse)
async def generate_recipes(request: GenerateRecipeRequest):
    """
    Triggers the cook_agent to generate recipes.
    Filters out expired ingredients before sending to the LLM.
    """
    try:
        ingredients = database.get_ingredients_by_ids(request.ingredient_ids)
        
        # 1. MHD-Inferenzfilter: Filter out expired ingredients
        today_str = datetime.now().strftime("%Y-%m-%d")
        valid_ingredients = [ing for ing in ingredients if ing.expiresAt >= today_str]
        
        # 2. Strip metadata (id, createdAt) before passing to LLM
        clean_ingredients_data = [
            {
                "name": ing.name,
                "quantity": ing.quantity,
                "unit": ing.unit,
                "expiresAt": ing.expiresAt
            }
            for ing in valid_ingredients
        ]
        
        # If all ingredients were expired or none were found
        if not clean_ingredients_data:
            return RecipeResponse(recipes=[])

        # 3. Call the cook_agent
        response = await run_cook_agent(clean_ingredients_data)
        return response
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Agent Inference Error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
