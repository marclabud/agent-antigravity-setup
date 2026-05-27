<template>
  <div class="bg-white border border-[#EBE8E2] rounded-2xl shadow-card overflow-hidden transition-all hover:-translate-y-[2px] hover:shadow-card-hover">
    <div class="p-5">
      <div class="flex justify-between items-start mb-3">
        <h3 class="text-xl font-bold text-[#1F1F1F] leading-tight">{{ recipe.title }}</h3>
        <span class="inline-flex items-center px-2.5 py-1 rounded-full text-xs font-bold tracking-wide bg-[#6BA368]/10 text-[#6BA368] whitespace-nowrap ml-3">
          {{ formattedMatchScore }} Match
        </span>
      </div>
      
      <div class="flex items-center space-x-4 text-sm text-[#666666] mb-4 font-medium">
        <div class="flex items-center">
          <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4 mr-1" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
          {{ recipe.estimatedTimeMinutes }} Min.
        </div>
      </div>

      <!-- AI Insight Box -->
      <div class="mb-5 p-3 bg-[#F4A261]/5 border border-[#F4A261]/20 rounded-xl flex items-start space-x-3">
        <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5 text-[#F4A261] shrink-0 mt-0.5" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
          <path stroke-linecap="round" stroke-linejoin="round" d="M13 10V3L4 14h7v7l9-11h-7z" />
        </svg>
        <p class="text-sm text-[#1F1F1F] font-medium leading-snug">
          {{ recipe.foodWastePriorityReason }}
        </p>
      </div>

      <!-- Ingredients Grid -->
      <div class="grid grid-cols-2 gap-4 mb-6">
        <div>
          <h4 class="text-xs font-bold tracking-wider text-[#666666] uppercase mb-2">Verwendet</h4>
          <ul class="space-y-1">
            <li v-for="ing in recipe.usedIngredients" :key="ing" class="text-sm flex items-start">
              <span class="text-[#6BA368] mr-1.5 shrink-0 mt-0.5">✓</span>
              <span class="text-[#1F1F1F]">{{ ing }}</span>
            </li>
          </ul>
        </div>
        
        <div>
          <h4 class="text-xs font-bold tracking-wider text-[#666666] uppercase mb-2">Fehlt noch</h4>
          <ul v-if="recipe.missingRequiredIngredients.length > 0" class="space-y-1">
            <li v-for="ing in recipe.missingRequiredIngredients" :key="ing" class="text-sm flex items-start">
              <span class="text-[#D84C3F] mr-1.5 shrink-0 mt-0.5">•</span>
              <span class="text-[#1F1F1F]">{{ ing }}</span>
            </li>
          </ul>
          <div v-else class="text-sm font-medium text-[#6BA368] flex items-center">
            <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4 mr-1" viewBox="0 0 20 20" fill="currentColor">
              <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd" />
            </svg>
            Alles da!
          </div>
        </div>
      </div>

      <!-- Optional Ingredients -->
      <div v-if="recipe.optionalIngredients.length > 0" class="mb-5">
        <h4 class="text-xs font-bold tracking-wider text-[#666666] uppercase mb-1">Optional verfeinern</h4>
        <p class="text-sm text-[#666666]">{{ recipe.optionalIngredients.join(', ') }}</p>
      </div>

      <!-- Steps -->
      <div class="mb-5">
        <h4 class="text-xs font-bold tracking-wider text-[#666666] uppercase mb-3">Zubereitung</h4>
        <ol class="space-y-3 pl-0 list-none counter-reset-steps">
          <li v-for="(step, i) in recipe.steps" :key="i" class="text-sm text-[#1F1F1F] relative pl-7 leading-relaxed">
            <span class="absolute left-0 top-0 w-5 h-5 rounded-full bg-[#F7F5F2] text-[#666666] text-xs font-bold flex items-center justify-center">{{ i + 1 }}</span>
            {{ step }}
          </li>
        </ol>
      </div>

      <div class="text-xs text-[#666666] italic mb-5 pl-3 border-l-2 border-[#EBE8E2]">
        {{ recipe.explanation }}
      </div>
      
      <button class="w-full py-3 px-4 bg-[#D84C3F] hover:bg-[#c24438] text-white font-bold rounded-xl transition-colors shadow-sm">
        Jetzt kochen
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import type { Recipe } from '~/types'

const props = defineProps<{
  recipe: Recipe
}>()

const formattedMatchScore = computed(() => {
  return Math.round(props.recipe.matchScore * 100) + '%'
})
</script>
