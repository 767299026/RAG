<script setup>
import { ref } from 'vue'
import Banner from '../components/Banner.vue'
import AskInput from '../components/AskInput.vue'
import QaCard from '../components/QaCard.vue'
import { askQuestion } from '../api'

const qaHistory = ref([])
const loading = ref(false)

const handleAsk = async (question) => {
  loading.value = true
  try {
    const res = await askQuestion(question)
    qaHistory.value.unshift({
      question,
      answer: res.answer,
      sources: res.sources || [],
      time: new Date().toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' }),
    })
  } catch (e) {
    qaHistory.value.unshift({
      question,
      answer: '抱歉，回答失败了。请检查后端服务是否正常运行。',
      sources: [],
      time: new Date().toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' }),
    })
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div>
    <Banner title="智能问答" subtitle="基于知识库的 AI 问答，上传攻略后即可开始提问" />
    <div class="max-w-4xl mx-auto px-6 -mt-8 relative z-10 space-y-6 pb-12">
      <!-- 输入框 -->
      <AskInput :loading="loading" @submit="handleAsk" />

      <!-- 历史记录 -->
      <div v-if="qaHistory.length" class="space-y-4">
        <h2 class="text-lg font-bold text-text flex items-center gap-2">
          <span>📝</span> 问答记录
        </h2>
        <QaCard
          v-for="(qa, i) in qaHistory"
          :key="i"
          v-bind="qa"
        />
      </div>

      <!-- 空状态 -->
      <div v-else class="text-center py-16">
        <div class="text-5xl mb-4">🤖</div>
        <p class="text-text-muted">还没有问答记录</p>
        <p class="text-sm text-text-light mt-1">输入你的第一个问题试试吧</p>
      </div>
    </div>
  </div>
</template>
