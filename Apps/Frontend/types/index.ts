export type Ingredient = {
  id: string
  name: string
  quantity: number
  unit: "g" | "kg" | "ml" | "l" | "piece"
  expiresAt: string  // Format: YYYY-MM-DD
  createdAt: string  // ISO-Timestamp
}

export type IngredientCreate = Omit<Ingredient, 'id' | 'createdAt'>

export type Recipe = {
  title: string
  matchScore: number               // Dezimalwert zwischen 0.0 und 1.0
  foodWastePriorityReason: string   // AI Insight Erklärung
  estimatedTimeMinutes: number
  usedIngredients: string[]        // Genutzte Zutaten
  missingRequiredIngredients: string[] // Fehlende Zutaten
  optionalIngredients: string[]    // Optionale Zutaten
  steps: string[]                  // Schritt-für-Schritt
  explanation: string              // Begründung des Koch-Agenten
}

export type RecipeResponse = {
  recipes: Recipe[]
}

export type GenerateRecipeRequest = {
  ingredient_ids: string[]
}
