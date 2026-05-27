<template>
  <div class="bg-white border border-[#EBE8E2] rounded-2xl p-4 shadow-card hover:shadow-card-hover transition-shadow relative group">
    <div v-if="!isEditing" class="flex flex-col space-y-2">
      <div class="flex justify-between items-start">
        <div>
          <h3 class="font-bold text-lg text-[#1F1F1F] leading-tight">{{ ingredient.name }}</h3>
          <p class="text-[#666666] text-sm mt-1">
            {{ ingredient.quantity }} {{ translateUnit(ingredient.unit) }} &bull; MHD: {{ formatDate(ingredient.expiresAt) }}
          </p>
        </div>
        
        <!-- Status Badge -->
        <span class="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold tracking-wide" :class="statusBadge.classes">
          {{ statusBadge.label }}
        </span>
      </div>
      
      <!-- Actions overlay on hover -->
      <div class="absolute bottom-4 right-4 opacity-0 group-hover:opacity-100 transition-opacity flex space-x-2">
        <button @click="startEditing" class="p-2 rounded-lg bg-[#F7F5F2] hover:bg-[#EBE8E2] text-[#666666] hover:text-[#1F1F1F] transition-colors" title="Bearbeiten">
          <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
            <path stroke-linecap="round" stroke-linejoin="round" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
          </svg>
        </button>
        <button @click="$emit('delete', ingredient.id)" class="p-2 rounded-lg bg-[#F7F5F2] hover:bg-[#D84C3F]/10 text-[#D84C3F] transition-colors" title="Löschen">
          <svg xmlns="http://www.w3.org/2000/svg" class="h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
            <path stroke-linecap="round" stroke-linejoin="round" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
          </svg>
        </button>
      </div>
    </div>
    
    <!-- Inline Edit Form -->
    <div v-else class="space-y-3">
      <div class="flex space-x-2">
        <div class="flex-1">
          <input v-model="editForm.name" type="text" class="w-full px-2 py-1 text-sm border border-[#EBE8E2] rounded focus:outline-none focus:ring-1 focus:ring-[#D84C3F]" placeholder="Name">
        </div>
        <div class="w-16">
          <input v-model.number="editForm.quantity" type="number" step="0.1" class="w-full px-2 py-1 text-sm border border-[#EBE8E2] rounded focus:outline-none focus:ring-1 focus:ring-[#D84C3F]">
        </div>
        <div class="w-20">
          <select v-model="editForm.unit" class="w-full px-1 py-1 text-sm border border-[#EBE8E2] rounded focus:outline-none focus:ring-1 focus:ring-[#D84C3F] bg-white">
            <option value="g">g</option>
            <option value="kg">kg</option>
            <option value="ml">ml</option>
            <option value="l">l</option>
            <option value="piece">Stück</option>
          </select>
        </div>
      </div>
      <div class="flex items-center space-x-2">
        <input v-model="editForm.expiresAt" type="date" class="flex-1 px-2 py-1 text-sm border border-[#EBE8E2] rounded focus:outline-none focus:ring-1 focus:ring-[#D84C3F] bg-white">
        <button @click="saveEdit" class="px-3 py-1 bg-[#6BA368] text-white text-sm font-bold rounded hover:bg-[#5a8a57] transition-colors">OK</button>
        <button @click="cancelEdit" class="px-3 py-1 bg-[#F7F5F2] text-[#666666] text-sm font-bold rounded hover:bg-[#EBE8E2] transition-colors">Abbrechen</button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import type { Ingredient, IngredientCreate } from '~/types'

const props = defineProps<{
  ingredient: Ingredient
}>()

const emit = defineEmits<{
  (e: 'update', id: string, data: IngredientCreate): void
  (e: 'delete', id: string): void
}>()

const isEditing = ref(false)
const editForm = ref<IngredientCreate>({
  name: '',
  quantity: 0,
  unit: 'piece',
  expiresAt: ''
})

const startEditing = () => {
  editForm.value = {
    name: props.ingredient.name,
    quantity: props.ingredient.quantity,
    unit: props.ingredient.unit,
    expiresAt: props.ingredient.expiresAt
  }
  isEditing.value = true
}

const cancelEdit = () => {
  isEditing.value = false
}

const saveEdit = () => {
  emit('update', props.ingredient.id, { ...editForm.value })
  isEditing.value = false
}

const formatDate = (dateStr: string) => {
  const date = new Date(dateStr)
  return new Intl.DateTimeFormat('de-DE', { day: '2-digit', month: '2-digit', year: 'numeric' }).format(date)
}

const translateUnit = (unit: string) => {
  if (unit === 'piece') return 'Stück'
  return unit
}

const statusBadge = computed(() => {
  const todayStr = new Date().toISOString().split('T')[0]
  
  if (props.ingredient.expiresAt < todayStr) {
    return {
      label: 'Abgelaufen',
      classes: 'bg-[#D84C3F]/10 text-[#D84C3F]'
    }
  } else if (props.ingredient.expiresAt === todayStr) {
    return {
      label: 'Läuft heute ab',
      classes: 'bg-[#F4A261]/10 text-[#F4A261]'
    }
  } else {
    return {
      label: 'Frisch',
      classes: 'bg-[#6BA368]/10 text-[#6BA368]'
    }
  }
})
</script>
