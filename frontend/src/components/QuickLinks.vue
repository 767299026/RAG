<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()

const links = [
  { icon: '💬', title: '智能问答', desc: '向知识库提问', path: '/ask', color: 'from-violet-500 to-purple-500' },
  { icon: '📚', title: '攻略文档', desc: '管理知识库', path: '/documents', color: 'from-cyan-500 to-blue-500' },
  { icon: '📤', title: '上传攻略', desc: '添加新文档', path: '/upload', color: 'from-pink-500 to-rose-500' },
]
</script>

<template>
  <div class="grid grid-cols-3 gap-4">
    <div
      v-for="link in links"
      :key="link.path"
      class="card p-5 cursor-pointer group"
      @click="router.push(link.path)"
    >
      <div
        class="w-12 h-12 rounded-xl bg-gradient-to-br flex items-center justify-center text-white text-xl mb-3 shadow-btn group-hover:shadow-btn-hover transition-all duration-300 group-hover:scale-110"
        :class="link.color"
      >
        {{ link.icon }}
      </div>
      <h3 class="text-sm font-bold text-text group-hover:text-primary transition-colors">{{ link.title }}</h3>
      <p class="text-xs text-text-light mt-1">{{ link.desc }}</p>
    </div>
  </div>
</template>
