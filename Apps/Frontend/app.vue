<template>
  <div class="min-h-screen pb-20">
    <header class="bg-white border-b border-[#EBE8E2] sticky top-0 z-10 shadow-sm">
      <div class="max-w-2xl mx-auto px-4 py-4 flex items-center justify-between">
        <div class="flex items-center space-x-2 text-[#D84C3F]">
          <svg xmlns="http://www.w3.org/2000/svg" class="h-8 w-8 stroke-current fill-none" viewBox="0 0 24 24" stroke-width="1.5">
            <path stroke-linecap="round" stroke-linejoin="round" d="M15.59 14.37a6 6 0 01-5.84 7.38v-4.8m5.84-2.58a14.98 14.98 0 006.16-12.12A14.98 14.98 0 009.64 8.38m6.06 6a14.68 14.68 0 01-6.06-6m6.06 6H7.5a6.07 6.07 0 01-6-6v-.37a6.07 6.07 0 016-6h3.06m0 0a14.98 14.98 0 0012.12-6.16" />
          </svg>
          <div>
            <h1 class="text-xl font-extrabold tracking-tight text-[#1F1F1F] leading-none">NoFoodWaste</h1>
            <p class="text-[10px] font-bold text-[#666666] uppercase tracking-wider">Dein intelligenter Assistent</p>
          </div>
        </div>
      </div>
    </header>

    <main class="max-w-2xl mx-auto px-4 mt-8 space-y-12">
      <!-- Section: Meine Lebensmittel -->
      <section>
        <div class="flex items-center mb-4">
          <span class="text-2xl mr-2">🍎</span>
          <h2 class="text-xl font-bold text-[#1F1F1F]">Meine Lebensmittel</h2>
        </div>
        
        <div v-if="pendingIngredients" class="flex justify-center py-8">
          <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-[#D84C3F]"></div>
        </div>
        
        <div v-else class="space-y-4">
          <div v-if="ingredients.length === 0" class="text-center py-8 bg-white border border-[#EBE8E2] rounded-2xl border-dashed">
            <p class="text-[#666666]">Du hast noch keine Lebensmittel erfasst.</p>
          </div>
          
          <div class="space-y-3">
            <IngredientCard 
              v-for="ing in ingredients" 
              :key="ing.id" 
              :ingredient="ing" 
              @update="handleUpdateIngredient"
              @delete="handleDeleteIngredient"
            />
          </div>
          
          <IngredientForm @save="handleAddIngredient" />
        </div>
      </section>

      <!-- Section: Rezeptvorschläge -->
      <section>
        <div class="flex items-center mb-4">
          <span class="text-2xl mr-2">🍳</span>
          <h2 class="text-xl font-bold text-[#1F1F1F]">Rezeptvorschläge</h2>
        </div>

        <div class="mb-6">
          <button 
            @click="generateRecipes" 
            :disabled="isGenerating || ingredients.length === 0"
            class="w-full py-4 px-4 bg-white border-2 border-[#D84C3F] hover:bg-[#D84C3F]/5 text-[#D84C3F] font-bold rounded-2xl transition-colors shadow-sm disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center space-x-2"
          >
            <span v-if="isGenerating" class="animate-spin h-5 w-5 border-2 border-[#D84C3F] border-t-transparent rounded-full mr-2"></span>
            <span>Ideen finden ({{ ingredients.length }} Zutaten)</span>
          </button>
        </div>

        <div v-if="recipes.length > 0" class="space-y-6">
          <RecipeCard 
            v-for="(recipe, index) in recipes" 
            :key="index" 
            :recipe="recipe" 
          />
        </div>
        <div v-else-if="!isGenerating && hasGeneratedOnce" class="text-center py-8 bg-white border border-[#EBE8E2] rounded-2xl border-dashed">
          <p class="text-[#666666]">Der Koch-Agent konnte mit den aktuellen Zutaten (z.B. weil sie abgelaufen sind) leider keine passenden Rezepte finden.</p>
        </div>
      </section>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { useApi } from '~/composables/useApi'
import type { Ingredient, IngredientCreate, Recipe } from '~/types'

const api = useApi()

// Ingredients state
const { data: ingredientsData, pending: pendingIngredients, refresh: refreshIngredients } = api.getIngredients()

// Sort ingredients: soon to expire first
const ingredients = computed(() => {
  if (!ingredientsData.value) return []
  return [...ingredientsData.value].sort((a, b) => {
    return new Date(a.expiresAt).getTime() - new Date(b.expiresAt).getTime()
  })
})

const handleAddIngredient = async (data: IngredientCreate) => {
  await api.addIngredient(data)
  refreshIngredients()
}

const handleUpdateIngredient = async (id: string, data: IngredientCreate) => {
  await api.updateIngredient(id, data)
  refreshIngredients()
}

const handleDeleteIngredient = async (id: string) => {
  await api.deleteIngredient(id)
  refreshIngredients()
}

// Recipes state
const recipes = ref<Recipe[]>([])
const isGenerating = ref(false)
const hasGeneratedOnce = ref(false)

const generateRecipes = async () => {
  if (ingredients.value.length === 0) return
  
  isGenerating.value = true
  hasGeneratedOnce.value = false
  
  try {
    const ids = ingredients.value.map(i => i.id)
    const response = await api.generateRecipes({ ingredient_ids: ids })
    recipes.value = response.recipes
    hasGeneratedOnce.value = true
  } catch (err) {
    console.error("Failed to generate recipes:", err)
    alert("Fehler bei der Rezeptgenerierung. Bitte stelle sicher, dass das Backend läuft und der API Key korrekt gesetzt ist.")
  } finally {
    isGenerating.value = false
  }
}
</script>
