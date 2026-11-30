<template>
  <div v-loading="loading">
    <!-- 顶部信息 -->
    <el-card class="page-card">
      <div class="info-bar">
        <div>
          <el-tag :type="room?.own_side === 'blue' ? '' : 'danger'" size="large">
            己方{{ room?.own_side === 'blue' ? '蓝方' : '红方' }}
          </el-tag>
          <span style="margin-left:12px">对手：{{ room?.opponent_name || '未命名' }}</span>
          <el-tag style="margin-left:12px" :type="room?.status === 'completed' ? 'info' : 'success'">
            {{ room?.status === 'completed' ? '已完成' : '进行中' }}
          </el-tag>
        </div>
        <div v-if="room?.status === 'in_progress'" class="step-tip">
          当前第 {{ room.current_step + 1 }}/20 步：
          <strong>{{ stepHint }}</strong>
        </div>
      </div>
    </el-card>

    <!-- 棋盘 -->
    <el-card v-if="room" class="page-card">
      <el-row :gutter="16">
        <el-col :span="12">
          <div class="side-title blue-text">蓝方</div>
          <div v-for="(slots, phase) in BOARD_SLOTS.blue" :key="phase" class="phase-row">
            <div class="phase-label">{{ phaseLabel(phase) }}</div>
            <div class="slot-wrap">
              <div v-for="step in slots" :key="step" class="slot"
                :class="{ active: isActive(step) }" @click="onSlotClick(step)">
                <template v-if="actionFor(step)">
                  <img :src="actionFor(step)!.hero.square_image_url" class="slot-img" />
                  <div class="slot-name">
                    {{ actionFor(step)!.hero.name_cn || actionFor(step)!.hero.name_en }}
                  </div>
                  <el-tag v-if="actionFor(step)!.is_external" size="small" type="warning">池外</el-tag>
                </template>
                <template v-else>
                  <div class="slot-empty">{{ phase === 'ban1' || phase === 'ban2' ? 'BAN' : 'PICK' }}</div>
                </template>
              </div>
            </div>
          </div>
        </el-col>

        <el-col :span="12">
          <div class="side-title red-text">红方</div>
          <div v-for="(slots, phase) in BOARD_SLOTS.red" :key="phase" class="phase-row">
            <div class="phase-label">{{ phaseLabel(phase) }}</div>
            <div class="slot-wrap">
              <div v-for="step in slots" :key="step" class="slot"
                :class="{ active: isActive(step) }" @click="onSlotClick(step)">
                <template v-if="actionFor(step)">
                  <img :src="actionFor(step)!.hero.square_image_url" class="slot-img" />
                  <div class="slot-name">
                    {{ actionFor(step)!.hero.name_cn || actionFor(step)!.hero.name_en }}
                  </div>
                  <el-tag v-if="actionFor(step)!.is_external" size="small" type="warning">池外</el-tag>
                </template>
                <template v-else>
                  <div class="slot-empty">{{ phase === 'ban1' || phase === 'ban2' ? 'BAN' : 'PICK' }}</div>
                </template>
              </div>
            </div>
          </div>
        </el-col>
      </el-row>
    </el-card>

    <!-- AI 面板 -->
    <el-card class="page-card">
      <template #header>
        <div class="card-header">
          <span>AI 教练</span>
          <div>
            <el-button size="small" type="primary" plain @click="onAi('recommend')">当前步建议</el-button>
            <el-button size="small" type="success" plain @click="onAi('lineup')">阵容评估</el-button>
          </div>
        </div>
      </template>
      <div v-if="aiText" class="ai-text">{{ aiText }}</div>
      <el-empty v-else description="点击按钮获取 AI 建议" :image-size="60" />
    </el-card>

    <!-- 操作区 -->
    <el-card v-if="canOperate">
      <template #header>
        <div class="card-header">
          <span>选择英雄（{{ isOwnPick ? '池内主列表' : '全量英雄' }}）</span>
          <el-button type="primary" :disabled="!selected" @click="confirm">确认选择</el-button>
        </div>
      </template>

      <div class="hero-grid">
        <div v-for="h in suggestion?.internal" :key="h.id" class="grid-item"
          :class="{ selected: selected?.heroId === h.id }" @click="selectHero(h, false)">
          <img :src="h.square_image_url" class="grid-img" />
          <div class="grid-name">{{ h.name_cn || h.name_en }}</div>
        </div>
      </div>

      <el-collapse v-if="isOwnPick && suggestion?.external.length" style="margin-top:12px">
        <el-collapse-item :title="`池外参考（${suggestion.external.length}）— 仅作建议，不替代池内主列表`" name="ext">
          <div class="hero-grid">
            <div v-for="h in suggestion.external" :key="h.id" class="grid-item external-item"
              :class="{ selected: selected?.heroId === h.id }" @click="selectHero(h, true)">
              <img :src="h.square_image_url" class="grid-img" />
              <div class="grid-name">{{ h.name_cn || h.name_en }}</div>
            </div>
          </div>
        </el-collapse-item>
      </el-collapse>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, onUnmounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { applyAction, getAiLineup, getAiRecommend, getRoom, getSuggestions } from '@/api/bp'
import { BOARD_SLOTS, BP_FLOW } from '@/constants/bpFlow'
import { useAuthStore } from '@/stores/auth'
import type { BPRoom, Hero, Suggestion } from '@/types'

const route = useRoute()
const auth = useAuthStore()
const roomId = Number(route.params.id)

const room = ref<BPRoom | null>(null)
const suggestion = ref<Suggestion | null>(null)
const selected = ref<{ heroId: number; external: boolean } | null>(null)
const aiText = ref('')
const loading = ref(false)
let timer: ReturnType<typeof setInterval>

const currentFlow = computed(() =>
  room.value?.status === 'in_progress' ? BP_FLOW[room.value.current_step] : null,
)
const isOwnPick = computed(() => {
  if (!currentFlow.value || !room.value) return false
  return currentFlow.value.type === 'pick' && room.value.own_side === currentFlow.value.side
})
const canOperate = computed(
  () => auth.isCoach && room.value?.status === 'in_progress',
)
const stepHint = computed(() => {
  if (!currentFlow.value) return ''
  const sideText = currentFlow.value.side === 'blue' ? '蓝方' : '红方'
  const typeText = currentFlow.value.type === 'ban' ? '禁用' : '选用'
  const own = room.value?.own_side === currentFlow.value.side ? '己方' : '对方'
  return `${own}（${sideText}）${typeText}英雄`
})

function actionFor(step: number) {
  return room.value?.actions.find((a) => a.step_index === step) || null
}
function isActive(step: number) {
  return room.value?.status === 'in_progress' && room.value.current_step === step
}
function phaseLabel(phase: string) {
  return { ban1: '一轮 Ban', pick1: '一轮 Pick', ban2: '二轮 Ban', pick2: '二轮 Pick' }[phase] || phase
}
function onSlotClick(step: number) {
  if (isActive(step)) window.scrollTo({ top: document.body.scrollHeight, behavior: 'smooth' })
}

function selectHero(h: Hero, external: boolean) {
  selected.value = { heroId: h.id, external }
}

async function confirm() {
  if (!selected.value) return
  loading.value = true
  try {
    await applyAction(roomId, selected.value.heroId, selected.value.external)
    selected.value = null
    aiText.value = ''
    await loadAll()
  } finally {
    loading.value = false
  }
}

async function onAi(kind: 'recommend' | 'lineup') {
  loading.value = true
  try {
    const { data } = kind === 'recommend'
      ? await getAiRecommend(roomId)
      : await getAiLineup(roomId)
    aiText.value = data.content
  } finally {
    loading.value = false
  }
}

async function loadAll() {
  room.value = (await getRoom(roomId)).data
  if (room.value.status === 'in_progress') {
    suggestion.value = (await getSuggestions(roomId)).data
  } else {
    suggestion.value = null
  }
}

onMounted(async () => {
  await loadAll()
  timer = setInterval(async () => {
    if (!loading.value) {
      const before = room.value?.current_step
      room.value = (await getRoom(roomId)).data
      if (room.value.status === 'in_progress' && before !== room.value.current_step) {
        suggestion.value = (await getSuggestions(roomId)).data
      }
    }
  }, 3000)
})

onUnmounted(() => clearInterval(timer))
</script>

<style scoped>
.info-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 8px;
}
.step-tip {
  color: #38bdf8;
}
.side-title {
  text-align: center;
  font-size: 18px;
  font-weight: bold;
  margin-bottom: 12px;
}
.blue-text {
  color: #38bdf8;
}
.red-text {
  color: #f87171;
}
.phase-row {
  margin-bottom: 12px;
}
.phase-label {
  font-size: 12px;
  color: #94a3b8;
  margin-bottom: 6px;
}
.slot-wrap {
  display: flex;
  gap: 8px;
}
.slot {
  flex: 1;
  min-width: 0;
  border: 1px solid #1e293b;
  border-radius: 8px;
  padding: 6px;
  text-align: center;
  background: #0b1220;
  cursor: pointer;
}
.slot.active {
  border-color: #facc15;
  box-shadow: 0 0 8px rgba(250, 204, 21, 0.5);
}
.slot-img {
  width: 100%;
  height: 56px;
  object-fit: cover;
  border-radius: 6px;
}
.slot-name {
  font-size: 12px;
  margin-top: 4px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.slot-empty {
  height: 78px;
  line-height: 78px;
  color: #475569;
  font-size: 13px;
}
.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.ai-text {
  white-space: pre-wrap;
  line-height: 1.7;
  color: #e2e8f0;
}
.hero-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(90px, 1fr));
  gap: 10px;
}
.grid-item {
  border: 1px solid #1e293b;
  border-radius: 8px;
  padding: 6px;
  text-align: center;
  cursor: pointer;
  background: #0b1220;
}
.grid-item.selected {
  border-color: #facc15;
  box-shadow: 0 0 8px rgba(250, 204, 21, 0.5);
}
.grid-item.external-item {
  border-style: dashed;
}
.grid-img {
  width: 100%;
  height: 56px;
  object-fit: cover;
  border-radius: 6px;
}
.grid-name {
  font-size: 12px;
  margin-top: 4px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
</style>
