<template>
  <el-card class="page-card">
    <template #header>BP 房间列表</template>
    <el-table :data="rooms" stripe @row-click="openRoom" style="cursor:pointer">
      <el-table-column prop="id" label="房间号" width="90" />
      <el-table-column prop="opponent_name" label="对手" />
      <el-table-column label="己方阵营" width="110">
        <template #default="{ row }">
          <el-tag :type="row.own_side === 'blue' ? '' : 'danger'">
            {{ row.own_side === 'blue' ? '蓝方' : '红方' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column label="状态" width="110">
        <template #default="{ row }">
          <el-tag :type="row.status === 'completed' ? 'info' : 'success'">
            {{ row.status === 'completed' ? '已完成' : '进行中' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="created_at" label="创建时间" width="220">
        <template #default="{ row }">{{ formatTime(row.created_at) }}</template>
      </el-table-column>
    </el-table>
  </el-card>

  <el-card v-if="auth.isCoach">
    <template #header>创建新房间</template>
    <el-form inline @submit.prevent>
      <el-form-item label="对手名称">
        <el-input v-model="opponent" placeholder="请输入对手名称" style="width:200px" />
      </el-form-item>
      <el-form-item label="己方阵营">
        <el-radio-group v-model="ownSide">
          <el-radio value="blue">蓝方</el-radio>
          <el-radio value="red">红方</el-radio>
        </el-radio-group>
      </el-form-item>
      <el-button type="primary" @click="onCreate">创建并进入</el-button>
    </el-form>
  </el-card>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { createRoom, listRooms } from '@/api/bp'
import { useAuthStore } from '@/stores/auth'
import type { BPRoom } from '@/types'

const auth = useAuthStore()
const router = useRouter()
const rooms = ref<BPRoom[]>([])
const opponent = ref('')
const ownSide = ref<'blue' | 'red'>('blue')

async function refresh() {
  rooms.value = (await listRooms()).data
}
onMounted(refresh)

function formatTime(t: string) {
  return new Date(t).toLocaleString('zh-CN', { hour12: false })
}

function openRoom(row: BPRoom) {
  router.push(`/bp/${row.id}`)
}

async function onCreate() {
  if (!opponent.value.trim()) return ElMessage.warning('请输入对手名称')
  const { data } = await createRoom(opponent.value.trim(), ownSide.value)
  ElMessage.success('房间已创建')
  router.push(`/bp/${data.id}`)
}
</script>
