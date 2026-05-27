import sqlite3
import uuid
import os
from datetime import datetime, timezone
from typing import List, Optional
from models import Ingredient, IngredientCreate

DB_NAME = os.getenv("SQLITE_DB_PATH", "food_waste.db")

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ingredients (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            quantity REAL NOT NULL,
            unit TEXT NOT NULL,
            expiresAt TEXT NOT NULL,
            createdAt TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def _row_to_ingredient(row: sqlite3.Row) -> Ingredient:
    return Ingredient(
        id=row["id"],
        name=row["name"],
        quantity=row["quantity"],
        unit=row["unit"],
        expiresAt=row["expiresAt"],
        createdAt=row["createdAt"]
    )

def get_all_ingredients() -> List[Ingredient]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM ingredients")
    rows = cursor.fetchall()
    conn.close()
    return [_row_to_ingredient(row) for row in rows]

def get_ingredients_by_ids(ingredient_ids: List[str]) -> List[Ingredient]:
    if not ingredient_ids:
        return []
    
    conn = get_connection()
    cursor = conn.cursor()
    placeholders = ",".join(["?"] * len(ingredient_ids))
    cursor.execute(f"SELECT * FROM ingredients WHERE id IN ({placeholders})", ingredient_ids)
    rows = cursor.fetchall()
    conn.close()
    return [_row_to_ingredient(row) for row in rows]

def add_ingredient(ingredient_create: IngredientCreate) -> Ingredient:
    conn = get_connection()
    cursor = conn.cursor()
    
    new_id = str(uuid.uuid4())
    created_at = datetime.now(timezone.utc).isoformat()
    
    cursor.execute("""
        INSERT INTO ingredients (id, name, quantity, unit, expiresAt, createdAt)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (new_id, ingredient_create.name, ingredient_create.quantity, ingredient_create.unit, ingredient_create.expiresAt, created_at))
    
    conn.commit()
    conn.close()
    
    return Ingredient(
        id=new_id,
        name=ingredient_create.name,
        quantity=ingredient_create.quantity,
        unit=ingredient_create.unit,
        expiresAt=ingredient_create.expiresAt,
        createdAt=created_at
    )

def update_ingredient(ingredient_id: str, ingredient_create: IngredientCreate) -> Optional[Ingredient]:
    conn = get_connection()
    cursor = conn.cursor()
    
    # Check if exists to preserve createdAt
    cursor.execute("SELECT createdAt FROM ingredients WHERE id = ?", (ingredient_id,))
    row = cursor.fetchone()
    
    if not row:
        conn.close()
        return None
        
    created_at = row["createdAt"]
    
    cursor.execute("""
        UPDATE ingredients
        SET name = ?, quantity = ?, unit = ?, expiresAt = ?
        WHERE id = ?
    """, (ingredient_create.name, ingredient_create.quantity, ingredient_create.unit, ingredient_create.expiresAt, ingredient_id))
    
    conn.commit()
    conn.close()
    
    return Ingredient(
        id=ingredient_id,
        name=ingredient_create.name,
        quantity=ingredient_create.quantity,
        unit=ingredient_create.unit,
        expiresAt=ingredient_create.expiresAt,
        createdAt=created_at
    )

def delete_ingredient(ingredient_id: str) -> bool:
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM ingredients WHERE id = ?", (ingredient_id,))
    deleted = cursor.rowcount > 0
    
    conn.commit()
    conn.close()
    
    return deleted
