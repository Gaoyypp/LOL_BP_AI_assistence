<template>
  <el-card>
    <template #header>
      <div class="card-header">
        <span>我的英雄池</span>
        <div>
          <el-button type="primary" @click="openAdd">添加英雄</el-button>
          <el-button type="success" plain @click="onStyle">AI 风格分析</el-button>
        </div>
      </div>
    </template>

    <el-table :data="pool" stripe>
      <el-table-column label="头像" width="80">
        <template #default="{ row }">
          <img :src="row.hero.square_image_url" class="hero-thumb" />
        </template>
      </el-table-column>
      <el-table-column label="英雄">
        <template #default="{ row }">{{ row.hero.name_cn || row.hero.name_en }}</template>
      </el-table-column>
      <el-table-column label="定位">
        <template #default="{ row }">
          <el-tag v-for="r in row.hero.roles" :key="r" size="small" style="margin-right:4px">
            {{ r }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column label="熟练度" width="220">
        <template #default="{ row }">
          <el-rate v-model="row.proficiency" :max="5" @change="onRate(row)" />
        </template>
      </el-table-column>
      <el-table-column label="操作" width="100">
        <template #default="{ row }">
          <el-button type="danger" size="small" @click="onDelete(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog v-model="dialogVisible" title="添加英雄" width="480px">
      <el-form label-position="top">
        <el-form-item label="选择英雄">
          <el-select v-model="selectedHero" filterable remote placeholder="输入英雄名称搜索"
            :remote-method="searchHero" :loading="searchLoading" style="width:100%">
            <el-option v-for="h in heroOptions" :key="h.id" :value="h.id"
              :label="h.name_cn || h.name_en" />
          </el-select>
        </el-form-item>
        <el-form-item label="熟练度">
          <el-rate v-model="newProficiency" :max="5" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="onAdd">确定</el-button>
      </template>
    </el-dialog>
  </el-card>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { addPool, deletePool, myPool, updatePool } from '@/api/pool'
import { listHeroes } from '@/api/hero'
import { getPlayerStyle } from '@/api/bp'
import { useAuthStore } from '@/stores/auth'
import type { Hero, PoolEntry } from '@/types'

const auth = useAuthStore()
const pool = ref<PoolEntry[]>([])
const dialogVisible = ref(false)
const heroOptions = ref<Hero[]>([])
const selectedHero = ref<number>()
const newProficiency = ref(3)
const searchLoading = ref(false)

async function refresh() {
  pool.value = (await myPool()).data
}
onMounted(refresh)

function openAdd() {
  selectedHero.value = undefined
  newProficiency.value = 3
  searchHero('')
  dialogVisible.value = true
}

async function searchHero(query: string) {
  searchLoading.value = true
  try {
    heroOptions.value = (await listHeroes(query)).data
  } finally {
    searchLoading.value = false
  }
}

async function onAdd() {
  if (!selectedHero.value) return ElMessage.warning('请选择英雄')
  await addPool(selectedHero.value, newProficiency.value)
  ElMessage.success('已添加')
  dialogVisible.value = false
  await refresh()
}

async function onRate(row: PoolEntry) {
  await updatePool(row.id, row.proficiency)
  ElMessage.success('熟练度已更新')
}

async function onDelete(row: PoolEntry) {
  await ElMessageBox.confirm(`确定删除 ${row.hero.name_cn || row.hero.name_en}？`, '确认', {
    type: 'warning',
  })
  await deletePool(row.id)
  ElMessage.success('已删除')
  await refresh()
}

async function onStyle() {
  if (!auth.user) return
  const { data } = await getPlayerStyle(auth.user.id)
  ElMessageBox.alert(data, 'AI 风格分析', { confirmButtonText: '知道了' })
}
</script>

<style scoped>
.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}
</style>
