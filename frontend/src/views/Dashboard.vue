<template>
  <div>
    <el-card class="page-card">
      <h2 style="margin-top:0">你好，{{ auth.user?.display_name || auth.user?.username }}</h2>
      <p style="color:#94a3b8">
        当前身份：{{ auth.isCoach ? '教练' : '队员' }}。
        {{ auth.isCoach ? '管理队伍英雄池并主导 BP。' : '维护个人英雄池，查看 AI 风格分析。' }}
      </p>
    </el-card>

    <el-row :gutter="16">
      <el-col :span="8">
        <el-card class="action-card">
          <el-icon class="action-icon"><User /></el-icon>
          <h3>队伍管理</h3>
          <p>建队、邀请码、成员与位置</p>
          <el-button type="primary" plain @click="router.push('/team')">前往</el-button>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card class="action-card">
          <el-icon class="action-icon"><Star /></el-icon>
          <h3>{{ auth.isCoach ? '全队英雄池' : '我的英雄池' }}</h3>
          <p>英雄熟练度与队伍总览</p>
          <el-button type="primary" plain
            @click="router.push(auth.isCoach ? '/pool/team' : '/pool/me')">前往</el-button>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card class="action-card">
          <el-icon class="action-icon"><Trophy /></el-icon>
          <h3>BP 房间</h3>
          <p>竞技征召与 AI 实时建议</p>
          <el-button type="primary" plain @click="router.push('/bp')">前往</el-button>
        </el-card>
      </el-col>
    </el-row>

    <el-card v-if="auth.isCoach" class="page-card" style="margin-top:16px">
      <template #header>英雄数据</template>
      <el-button type="warning" :loading="syncing" @click="onSync">立即同步 Data Dragon</el-button>
      <span style="margin-left:12px;color:#94a3b8">跟随游戏版本更新全量英雄</span>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { syncHeroes } from '@/api/hero'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const router = useRouter()
const syncing = ref(false)

async function onSync() {
  syncing.value = true
  try {
    const { data } = await syncHeroes()
    ElMessage.success(`同步完成：版本 ${data.version}，新增 ${data.created}，更新 ${data.updated}`)
  } finally {
    syncing.value = false
  }
}
</script>

<style scoped>
.action-card {
  text-align: center;
  min-height: 200px;
}
.action-icon {
  font-size: 36px;
  color: #38bdf8;
}
.action-card h3 {
  margin: 12px 0 4px;
}
.action-card p {
  color: #94a3b8;
  font-size: 13px;
  margin-bottom: 16px;
}
</style>
