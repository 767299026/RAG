<script setup>
defineProps({
  question: String,
  answer: String,
  sources: Array,
  time: String,
})
</script>

<template>
  <div class="card p-6 animate-slide-up">
    <!-- 问题 -->
    <div class="flex items-start gap-3 mb-4">
      <div class="w-8 h-8 rounded-full bg-primary/10 flex items-center justify-center text-primary text-sm flex-shrink-0">
        Q
      </div>
      <div class="flex-1">
        <p class="font-medium text-text">{{ question }}</p>
        <span v-if="time" class="text-xs text-text-light mt-1 block">{{ time }}</span>
      </div>
    </div>
    <!-- 回答 -->
    <div class="flex items-start gap-3">
      <div class="w-8 h-8 rounded-full bg-gradient-to-br from-primary to-accent flex items-center justify-center text-white text-sm flex-shrink-0">
        AI
      </div>
      <div class="flex-1">
        <div class="text-sm text-text leading-relaxed whitespace-pre-wrap">{{ answer }}</div>
        <!-- 来源引用 -->
        <div v-if="sources?.length" class="mt-3 flex flex-wrap gap-1.5">
          <span class="text-xs text-text-light">📎 来源：</span>
          <span
            v-for="(source, i) in sources"
            :key="i"
            class="tag-cyan tag text-xs"
          >
            {{ source }}
          </span>
        </div>
      </div>
    </div>
  </div>
</template>
