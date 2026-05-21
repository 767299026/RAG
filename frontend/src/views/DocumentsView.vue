<script setup>
import { ref, onMounted } from 'vue'
import Banner from '../components/Banner.vue'
import { getDocuments, getCollectionInfo } from '../api'

const documents = ref([])
const collectionInfo = ref(null)
const loading = ref(true)

onMounted(async () => {
  try {
    const [docs, info] = await Promise.all([getDocuments(), getCollectionInfo()])
    documents.value = docs.documents || []
    collectionInfo.value = info
  } catch (e) {
    console.error(e)
  } finally {
    loading.value = false
  }
})

const formatTime = (ts) => {
  if (!ts) return '-'
  return new Date(ts * 1000).toLocaleString('zh-CN')
}
</script>

<template>
  <div>
    <Banner title="攻略文档" subtitle="管理已上传的攻略文档，查看知识库状态" />
    <div class="max-w-4xl mx-auto px-6 -mt-8 relative z-10 space-y-6 pb-12">
      <!-- 知识库概览 -->
      <div class="card p-6">
        <h2 class="text-lg font-bold text-text mb-4 flex items-center gap-2">
          <span>📊</span> 知识库概览
        </h2>
        <div v-if="collectionInfo" class="grid grid-cols-3 gap-4">
          <div class="bg-primary/5 rounded-xl p-4 text-center">
            <p class="text-2xl font-bold text-primary">{{ collectionInfo.points_count }}</p>
            <p class="text-xs text-text-muted mt-1">文档块总数</p>
          </div>
          <div class="bg-accent/5 rounded-xl p-4 text-center">
            <p class="text-2xl font-bold text-accent">{{ collectionInfo.indexed_vectors_count }}</p>
            <p class="text-xs text-text-muted mt-1">索引向量</p>
          </div>
          <div class="bg-accent-pink/5 rounded-xl p-4 text-center">
            <p class="text-2xl font-bold text-accent-pink">{{ collectionInfo.segments_count }}</p>
            <p class="text-xs text-text-muted mt-1">存储段</p>
          </div>
        </div>
        <div v-else class="text-center py-8 text-text-light">
          {{ loading ? '加载中...' : '暂无数据' }}
        </div>
      </div>

      <!-- 文档列表 -->
      <div class="card p-6">
        <h2 class="text-lg font-bold text-text mb-4 flex items-center gap-2">
          <span>📚</span> 已上传文档
        </h2>
        <div v-if="documents.length" class="space-y-3">
          <div
            v-for="doc in documents"
            :key="doc.id"
            class="flex items-center justify-between p-4 rounded-xl bg-bg hover:bg-primary/5 transition-colors"
          >
            <div class="flex items-center gap-3">
              <span class="text-2xl">📄</span>
              <div>
                <p class="text-sm font-medium text-text">{{ doc.filename }}</p>
                <p class="text-xs text-text-light">
                  {{ doc.chunk_count }} 个文档块 · {{ formatTime(doc.upload_time) }}
                </p>
              </div>
            </div>
            <span class="tag">已索引</span>
          </div>
        </div>
        <div v-else class="text-center py-12">
          <div class="text-4xl mb-3">📭</div>
          <p class="text-text-muted">还没有上传任何文档</p>
          <router-link to="/upload" class="btn-primary inline-block mt-4 text-sm">
            上传第一份攻略
          </router-link>
        </div>
      </div>
    </div>
  </div>
</template>
