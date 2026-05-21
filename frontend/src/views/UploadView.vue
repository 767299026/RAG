<script setup>
import { ref } from 'vue'
import Banner from '../components/Banner.vue'
import UploadCard from '../components/UploadCard.vue'
import { uploadDocument } from '../api'

const uploadResult = ref(null)
const loading = ref(false)
const error = ref(null)

const handleUpload = async (file) => {
  loading.value = true
  error.value = null
  uploadResult.value = null
  try {
    const res = await uploadDocument(file)
    uploadResult.value = res
  } catch (e) {
    error.value = e.response?.data?.detail || '上传失败，请重试'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div>
    <Banner title="上传攻略" subtitle="上传游戏攻略文档，丰富你的知识库" />
    <div class="max-w-3xl mx-auto px-6 -mt-8 relative z-10 space-y-6 pb-12">
      <!-- 上传组件 -->
      <UploadCard :loading="loading" @upload="handleUpload" />

      <!-- 上传成功 -->
      <div v-if="uploadResult" class="card p-6 animate-slide-up">
        <div class="flex items-center gap-3 mb-4">
          <span class="text-3xl">✅</span>
          <div>
            <h3 class="text-lg font-bold text-text">上传成功</h3>
            <p class="text-sm text-text-muted">文档已自动处理并存入知识库</p>
          </div>
        </div>
        <div class="bg-emerald-50 rounded-xl p-4 space-y-2 text-sm">
          <p><span class="text-text-muted">文件名：</span>{{ uploadResult.filename }}</p>
          <p><span class="text-text-muted">文档 ID：</span>{{ uploadResult.doc_id }}</p>
          <p><span class="text-text-muted">文档块数：</span>{{ uploadResult.chunks_count }} 块</p>
        </div>
        <div class="mt-4 flex gap-3">
          <router-link to="/ask" class="btn-primary text-sm">
            去提问 →
          </router-link>
          <router-link to="/documents" class="btn-ghost text-sm">
            查看文档列表
          </router-link>
        </div>
      </div>

      <!-- 上传失败 -->
      <div v-if="error" class="card p-6 border-red-200 animate-slide-up">
        <div class="flex items-center gap-3">
          <span class="text-3xl">❌</span>
          <div>
            <h3 class="text-lg font-bold text-red-600">上传失败</h3>
            <p class="text-sm text-red-500">{{ error }}</p>
          </div>
        </div>
      </div>

      <!-- 使用说明 -->
      <div class="card p-6">
        <h3 class="text-lg font-bold text-text mb-4 flex items-center gap-2">
          <span>💡</span> 使用说明
        </h3>
        <div class="space-y-3 text-sm text-text-muted">
          <div class="flex items-start gap-2">
            <span class="text-primary font-bold">1.</span>
            <p>上传游戏攻略文档（支持 PDF、Markdown、TXT 格式）</p>
          </div>
          <div class="flex items-start gap-2">
            <span class="text-primary font-bold">2.</span>
            <p>系统自动将文档拆分为语义片段，存入向量数据库</p>
          </div>
          <div class="flex items-start gap-2">
            <span class="text-primary font-bold">3.</span>
            <p>在「智能问答」页面用自然语言提问，AI 会基于知识库回答</p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
