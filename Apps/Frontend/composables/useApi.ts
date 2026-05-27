import type { Ingredient, IngredientCreate, RecipeResponse, GenerateRecipeRequest } from '~/types'

export const useApi = () => {
  const config = useRuntimeConfig()
  const baseURL = config.public.apiBase as string

  // We use standard $fetch for client-side queries
  const apiFetch = $fetch.create({ baseURL })

  const getIngredients = () => {
    return useFetch<Ingredient[]>('/ingredients', { baseURL, server: false })
  }

  const addIngredient = (ingredient: IngredientCreate) => {
    return apiFetch<Ingredient>('/ingredients', {
      method: 'POST',
      body: ingredient
    })
  }

  const updateIngredient = (id: string, ingredient: IngredientCreate) => {
    return apiFetch<Ingredient>(`/ingredients/${id}`, {
      method: 'PUT',
      body: ingredient
    })
  }

  const deleteIngredient = (id: string) => {
    return apiFetch<{ message: string }>(`/ingredients/${id}`, {
      method: 'DELETE'
    })
  }

  const generateRecipes = (request: GenerateRecipeRequest) => {
    return apiFetch<RecipeResponse>('/recipes/generate', {
      method: 'POST',
      body: request
    })
  }

  return {
    getIngredients,
    addIngredient,
    updateIngredient,
    deleteIngredient,
    generateRecipes
  }
}
