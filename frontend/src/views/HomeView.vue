<script setup>
import { ref, onMounted } from 'vue'
import Banner from '../components/Banner.vue'
import QuickLinks from '../components/QuickLinks.vue'
import QaCard from '../components/QaCard.vue'
import StatusBar from '../components/StatusBar.vue'
import { getCollectionInfo } from '../api'

const recentQa = ref([
  {
    question: '那维莱特怎么配队？',
    answer: '推荐三种配队方案：纯水队（那维莱特+芙宁娜+夏洛蒂+万叶）、蒸发队（那维莱特+香菱+班尼特+钟离）、冻结队（那维莱特+甘雨+迪奥娜+万叶）。',
    sources: ['那维莱特培养攻略.md'],
    time: '刚刚',
  },
  {
    question: '推荐什么武器？',
    answer: '首选专武「万世流涌大典」，替代可选四风原典、金流监督、纯水流华。',
    sources: ['那维莱特培养攻略.md'],
    time: '5 分钟前',
  },
])

const collectionInfo = ref(null)

onMounted(async () => {
  try {
    collectionInfo.value = await getCollectionInfo()
  } catch (e) {
    console.error(e)
  }
})
</script>

<template>
  <div>
    <Banner />
    <div class="max-w-6xl mx-auto px-6 -mt-8 relative z-10 space-y-6 pb-12">
      <!-- 快速入口 -->
      <QuickLinks />

      <!-- 最近问答 -->
      <section>
        <div class="flex items-center justify-between mb-4">
          <h2 class="text-lg font-bold text-text flex items-center gap-2">
            <span>💬</span> 最近问答
          </h2>
          <router-link to="/ask" class="text-sm text-primary hover:underline">
            查看全部 →
          </router-link>
        </div>
        <div class="space-y-4">
          <QaCard
            v-for="qa in recentQa"
            :key="qa.question"
            v-bind="qa"
          />
        </div>
      </section>

      <!-- 系统状态 -->
      <StatusBar />
    </div>
  </div>
</template>
