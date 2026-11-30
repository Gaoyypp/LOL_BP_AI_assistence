<template>
  <el-card>
    <template #header>全队英雄池总览</template>
    <el-empty v-if="!teamId" description="暂无队伍信息" />
    <el-row v-else :gutter="16">
      <el-col v-for="(data, pos) in overview" :key="pos" :span="24" style="margin-bottom:16px">
        <el-card shadow="never">
          <template #header>
            <el-tag type="primary">{{ positionText(pos as string) }} - {{ data.username }}</el-tag>
          </template>
          <el-table :data="data.champions" size="small">
            <el-table-column label="头像" width="70">
              <template #default="{ row }">
                <img :src="heroImage(row.hero_id)" class="hero-thumb" style="width:40px;height:40px" />
              </template>
            </el-table-column>
            <el-table-column prop="hero_name" label="英雄" />
            <el-table-column label="熟练度" width="160">
              <template #default="{ row }">
                <el-rate :model-value="row.proficiency" disabled :max="5" />
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
    </el-row>
  </el-card>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { getMyTeam } from '@/api/team'
import { teamPoolOverview } from '@/api/pool'
import { listHeroes } from '@/api/hero'
import type { Hero } from '@/types'

interface OverviewChampion {
  pool_id: number
  hero_id: number
  hero_name: string
  proficiency: number
}
interface PositionData {
  user_id: number
  username: string
  display_name: string | null
  champions: OverviewChampion[]
}

const teamId = ref<number | null>(null)
const overview = ref<Record<string, PositionData>>({})
const heroes = ref<Hero[]>([])

const positionMap: Record<string, string> = {
  top: '上单', jungle: '打野', mid: '中单', adc: '下路', support: '辅助', unassigned: '未分配位置',
}
function positionText(p: string) {
  return positionMap[p] || p
}
function heroImage(id: number) {
  return heroes.value.find((h) => h.id === id)?.square_image_url || ''
}

onMounted(async () => {
  const { data: team } = await getMyTeam()
  if (!team) return
  teamId.value = team.id
  const { data } = await teamPoolOverview(team.id)
  overview.value = data as Record<string, PositionData>
  heroes.value = (await listHeroes()).data
})
</script>
