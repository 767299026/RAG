<script setup>
import { ref, onMounted } from 'vue'
import { getCollectionInfo } from '../api'

const info = ref(null)
const loading = ref(true)

onMounted(async () => {
  try {
    info.value = await getCollectionInfo()
  } catch (e) {
    console.error('获取集合信息失败:', e)
  } finally {
    loading.value = false
  }
})
</script>

<template>
  <div class="card p-4">
    <div class="flex items-center justify-between">
      <div class="flex items-center gap-6">
        <div class="flex items-center gap-2">
          <div class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></div>
          <span class="text-xs text-text-muted">服务在线</span>
        </div>
        <div v-if="info" class="flex items-center gap-4 text-xs text-text-light">
          <span>📚 知识库：{{ info.name }}</span>
          <span>📊 文档块：{{ info.points_count }}</span>
          <span>📦 索引向量：{{ info.indexed_vectors_count }}</span>
        </div>
        <div v-else-if="loading" class="text-xs text-text-light">加载中...</div>
        <div v-else class="text-xs text-text-light">暂无数据</div>
      </div>
      <div class="text-xs text-text-light">
        RAG · Qdrant · MiMo
      </div>
    </div>
  </div>
</template>
