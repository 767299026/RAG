<script setup>
import { ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'

const router = useRouter()
const route = useRoute()

const navItems = [
  { name: '首页', path: '/', icon: '🏠' },
  { name: '智能问答', path: '/ask', icon: '💬' },
  { name: '攻略文档', path: '/documents', icon: '📚' },
  { name: '上传攻略', path: '/upload', icon: '📤' },
]

const isActive = (path) => route.path === path
</script>

<template>
  <header class="sticky top-0 z-50 bg-surface/80 backdrop-blur-xl border-b border-primary/5">
    <div class="max-w-6xl mx-auto px-6 h-16 flex items-center justify-between">
      <!-- Logo -->
      <router-link to="/" class="flex items-center gap-2 group">
        <div class="w-9 h-9 rounded-xl bg-gradient-to-br from-primary to-accent flex items-center justify-center text-white text-lg shadow-btn">
          🎮
        </div>
        <span class="text-lg font-bold text-gradient group-hover:opacity-80 transition-opacity">
          GameGuide AI
        </span>
      </router-link>

      <!-- 导航 -->
      <nav class="flex items-center gap-1">
        <router-link
          v-for="item in navItems"
          :key="item.path"
          :to="item.path"
          class="px-4 py-2 rounded-xl text-sm font-medium transition-all duration-300"
          :class="isActive(item.path)
            ? 'bg-primary/10 text-primary'
            : 'text-text-muted hover:text-primary hover:bg-primary/5'"
        >
          <span class="mr-1.5">{{ item.icon }}</span>
          {{ item.name }}
        </router-link>
      </nav>
    </div>
  </header>
</template>
