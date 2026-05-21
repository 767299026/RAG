<script setup>
import { ref } from 'vue'

const emit = defineEmits(['upload'])
const props = defineProps({
  loading: Boolean,
})

const isDragging = ref(false)
const selectedFile = ref(null)

const handleDrop = (e) => {
  e.preventDefault()
  isDragging.value = false
  const file = e.dataTransfer?.files[0]
  if (file) selectFile(file)
}

const handleFileChange = (e) => {
  const file = e.target.files[0]
  if (file) selectFile(file)
}

const selectFile = (file) => {
  const allowed = ['.pdf', '.md', '.txt']
  const ext = '.' + file.name.split('.').pop()?.toLowerCase()
  if (!allowed.includes(ext)) {
    alert('只支持 PDF、Markdown、TXT 格式')
    return
  }
  selectedFile.value = file
}

const handleUpload = () => {
  if (!selectedFile.value || props.loading) return
  emit('upload', selectedFile.value)
}

const formatSize = (bytes) => {
  if (bytes < 1024) return bytes + ' B'
  if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB'
  return (bytes / (1024 * 1024)).toFixed(1) + ' MB'
}
</script>

<template>
  <div class="card p-6">
    <h3 class="text-lg font-bold text-text mb-4">📤 上传攻略文档</h3>
    <!-- 拖拽区域 -->
    <div
      class="border-2 border-dashed rounded-2xl p-8 text-center transition-all duration-300 cursor-pointer"
      :class="isDragging
        ? 'border-primary bg-primary/5 scale-[1.02]'
        : 'border-primary/15 hover:border-primary/30 hover:bg-primary/2'"
      @dragover.prevent="isDragging = true"
      @dragleave="isDragging = false"
      @drop="handleDrop"
      @click="$refs.fileInput.click()"
    >
      <input
        ref="fileInput"
        type="file"
        class="hidden"
        accept=".pdf,.md,.txt"
        @change="handleFileChange"
      />
      <div class="text-4xl mb-3">{{ isDragging ? '📥' : '📄' }}</div>
      <p class="text-sm text-text-muted mb-1">
        {{ isDragging ? '松开上传文件' : '拖拽文件到此处，或点击选择' }}
      </p>
      <p class="text-xs text-text-light">支持 PDF · Markdown · TXT</p>
    </div>
    <!-- 已选文件 -->
    <div v-if="selectedFile" class="mt-4 p-4 bg-primary/5 rounded-xl flex items-center justify-between">
      <div class="flex items-center gap-3">
        <span class="text-2xl">📄</span>
        <div>
          <p class="text-sm font-medium text-text">{{ selectedFile.name }}</p>
          <p class="text-xs text-text-light">{{ formatSize(selectedFile.size) }}</p>
        </div>
      </div>
      <div class="flex items-center gap-2">
        <button class="text-xs text-text-light hover:text-red-500 transition-colors" @click="selectedFile = null">
          ✕ 移除
        </button>
        <button
          class="btn-primary text-sm py-2 px-4"
          :class="{ 'opacity-60 cursor-not-allowed': loading }"
          :disabled="loading"
          @click="handleUpload"
        >
          {{ loading ? '上传中...' : '上传' }}
        </button>
      </div>
    </div>
  </div>
</template>
