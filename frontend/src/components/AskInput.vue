<script setup>
import { ref } from 'vue'

const emit = defineEmits(['submit'])
const props = defineProps({
  loading: Boolean,
})

const question = ref('')

const handleSubmit = () => {
  if (!question.value.trim() || props.loading) return
  emit('submit', question.value.trim())
}

const exampleQuestions = [
  '那维莱特怎么配队？',
  '推荐什么武器？',
  '输出手法是什么？',
]
</script>

<template>
  <div class="card p-6">
    <!-- 输入区域 -->
    <div class="flex gap-3 mb-4">
      <input
        v-model="question"
        class="input-field flex-1"
        placeholder="输入你的问题..."
        @keyup.enter="handleSubmit"
      />
      <button
        class="btn-primary flex items-center gap-2 whitespace-nowrap"
        :class="{ 'opacity-60 cursor-not-allowed': loading }"
        :disabled="loading"
        @click="handleSubmit"
      >
        <span v-if="loading" class="animate-spin">⏳</span>
        <span v-else>🔍</span>
        {{ loading ? '思考中...' : '提问' }}
      </button>
    </div>
    <!-- 示例问题 -->
    <div class="flex flex-wrap gap-2">
      <span class="text-xs text-text-light">试试问：</span>
      <button
        v-for="q in exampleQuestions"
        :key="q"
        class="tag hover:bg-primary/15 cursor-pointer transition-colors"
        @click="question = q"
      >
        {{ q }}
      </button>
    </div>
  </div>
</template>
