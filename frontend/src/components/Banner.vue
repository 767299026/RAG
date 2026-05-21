<script setup>
defineProps({
  title: String,
  subtitle: String,
})
</script>

<template>
  <section class="relative overflow-hidden rounded-b-3xl" style="height: 280px;">
    <!-- 背景渐变 -->
    <div class="absolute inset-0 bg-gradient-to-br from-purple-100 via-blue-50 to-pink-50"></div>
    <!-- 装饰光晕 -->
    <div class="absolute w-72 h-72 rounded-full opacity-20 bg-primary/30 blur-3xl" style="top: -40px; left: -60px;"></div>
    <div class="absolute w-56 h-56 rounded-full opacity-15 bg-accent/30 blur-3xl" style="bottom: -20px; right: -40px;"></div>
    <div class="absolute w-40 h-40 rounded-full opacity-10 bg-accent-pink/30 blur-3xl" style="top: 30%; left: 60%;"></div>
    <!-- 网格装饰 -->
    <div class="absolute inset-0 dot-grid opacity-30"></div>
    <!-- 内容 -->
    <div class="relative z-10 flex flex-col items-center justify-center h-full text-center px-6">
      <div class="inline-flex items-center gap-2 bg-white/60 backdrop-blur-sm px-4 py-1.5 rounded-full text-xs text-primary font-medium mb-4 shadow-sm">
        <span>✨</span>
        <span>AI 驱动的游戏攻略智能问答</span>
      </div>
      <h1 class="text-3xl md:text-4xl font-bold text-text mb-3">
        {{ title || '游戏攻略知识库' }}
      </h1>
      <p class="text-text-muted text-sm max-w-lg">
        {{ subtitle || '上传攻略文档，用自然语言提问，AI 帮你快速找到答案' }}
      </p>
    </div>
  </section>
</template>
