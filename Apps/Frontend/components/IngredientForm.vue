<template>
  <details class="group bg-white border border-[#EBE8E2] rounded-2xl shadow-card overflow-hidden transition-all duration-300 open:shadow-card-hover" :open="isOpen" @toggle="onToggle">
    <summary class="flex items-center justify-between p-4 cursor-pointer select-none outline-none focus-visible:bg-[#F7F5F2] font-semibold text-[#1F1F1F]">
      <div class="flex items-center space-x-3">
        <div class="w-8 h-8 rounded-full bg-[#F7F5F2] flex items-center justify-center text-[#D84C3F]">
          <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
            <path stroke-linecap="round" stroke-linejoin="round" d="M12 4v16m8-8H4" />
          </svg>
        </div>
        <span>Neues Lebensmittel hinzufügen</span>
      </div>
      <!-- Triangle marker -->
      <span class="transition-transform duration-200 group-open:rotate-180 text-[#666666]">
        <svg xmlns="http://www.w3.org/2000/svg" class="h-5 w-5" viewBox="0 0 20 20" fill="currentColor">
          <path fill-rule="evenodd" d="M5.293 7.293a1 1 0 011.414 0L10 10.586l3.293-3.293a1 1 0 111.414 1.414l-4 4a1 1 0 01-1.414 0l-4-4a1 1 0 010-1.414z" clip-rule="evenodd" />
        </svg>
      </span>
    </summary>
    
    <div class="p-4 pt-0 border-t border-[#EBE8E2]">
      <form @submit.prevent="handleSubmit" class="mt-4 space-y-4">
        <div>
          <label for="name" class="block text-sm font-bold text-[#1F1F1F] mb-1">Name</label>
          <input id="name" v-model="form.name" type="text" required class="w-full px-3 py-2 border border-[#EBE8E2] rounded-lg focus:outline-none focus:ring-2 focus:ring-[#D84C3F] focus:border-transparent transition-colors" placeholder="z.B. Zwiebeln">
        </div>
        
        <div class="grid grid-cols-2 gap-4">
          <div>
            <label for="quantity" class="block text-sm font-bold text-[#1F1F1F] mb-1">Menge</label>
            <input id="quantity" v-model.number="form.quantity" type="number" step="0.1" min="0" required class="w-full px-3 py-2 border border-[#EBE8E2] rounded-lg focus:outline-none focus:ring-2 focus:ring-[#D84C3F] focus:border-transparent transition-colors" placeholder="1.5">
          </div>
          <div>
            <label for="unit" class="block text-sm font-bold text-[#1F1F1F] mb-1">Einheit</label>
            <select id="unit" v-model="form.unit" required class="w-full px-3 py-2 border border-[#EBE8E2] rounded-lg focus:outline-none focus:ring-2 focus:ring-[#D84C3F] focus:border-transparent transition-colors bg-white">
              <option value="g">g</option>
              <option value="kg">kg</option>
              <option value="ml">ml</option>
              <option value="l">l</option>
              <option value="piece">Stück</option>
            </select>
          </div>
        </div>
        
        <div>
          <label for="expiresAt" class="block text-sm font-bold text-[#1F1F1F] mb-1">Ablaufdatum (MHD)</label>
          <input id="expiresAt" v-model="form.expiresAt" type="date" required class="w-full px-3 py-2 border border-[#EBE8E2] rounded-lg focus:outline-none focus:ring-2 focus:ring-[#D84C3F] focus:border-transparent transition-colors bg-white">
        </div>
        
        <button type="submit" class="w-full py-3 px-4 bg-[#D84C3F] hover:bg-[#c24438] text-white font-bold rounded-xl transition-colors shadow-sm disabled:opacity-50" :disabled="isSubmitting">
          {{ isSubmitting ? 'Speichert...' : 'Lebensmittel speichern' }}
        </button>
      </form>
    </div>
  </details>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import type { IngredientCreate } from '~/types'

const emit = defineEmits<{
  (e: 'save', ingredient: IngredientCreate): void
}>()

const isOpen = ref(false)
const isSubmitting = ref(false)

const getTomorrowDate = () => {
  const tomorrow = new Date()
  tomorrow.setDate(tomorrow.getDate() + 1)
  return tomorrow.toISOString().split('T')[0]
}

const defaultForm: IngredientCreate = {
  name: '',
  quantity: 1,
  unit: 'piece',
  expiresAt: getTomorrowDate()
}

const form = reactive({ ...defaultForm })

const onToggle = (event: Event) => {
  const details = event.target as HTMLDetailsElement
  isOpen.value = details.open
}

const handleSubmit = async () => {
  isSubmitting.value = true
  try {
    // Clone form data to emit
    emit('save', { ...form })
    // Reset form
    Object.assign(form, defaultForm)
    // Close the details element
    isOpen.value = false
  } finally {
    isSubmitting.value = false
  }
}
</script>

<style scoped>
/* Remove the default summary marker since we implemented our own custom triangle */
summary::-webkit-details-marker {
  display: none;
}
</style>
