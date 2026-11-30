<template>
  <div>
    <!-- 教练视图 -->
    <template v-if="auth.isCoach">
      <el-card v-if="!team" class="page-card">
        <template #header>创建队伍</template>
        <el-form inline @submit.prevent>
          <el-form-item label="队伍名称">
            <el-input v-model="teamName" placeholder="请输入队伍名称" style="width:260px" />
          </el-form-item>
          <el-button type="primary" @click="onCreate">创建</el-button>
        </el-form>
      </el-card>

      <template v-else>
        <el-card class="page-card">
          <template #header>队伍信息</template>
          <el-descriptions :column="1" border>
            <el-descriptions-item label="队伍名称">{{ team.name }}</el-descriptions-item>
            <el-descriptions-item label="邀请码">
              <el-tag size="large" type="success">{{ team.invite_code }}</el-tag>
              <el-button style="margin-left:12px" size="small" @click="onRegenerate">重新生成</el-button>
            </el-descriptions-item>
          </el-descriptions>
        </el-card>

        <el-card>
          <template #header>队员列表</template>
          <el-table :data="members" stripe>
            <el-table-column prop="username" label="用户名" />
            <el-table-column prop="display_name" label="昵称" />
            <el-table-column label="位置">
              <template #default="{ row }">{{ positionText(row.position) }}</template>
            </el-table-column>
            <el-table-column label="操作" width="120">
              <template #default="{ row }">
                <el-button type="danger" size="small" @click="onRemove(row)">移除</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </template>
    </template>

    <!-- 队员视图 -->
    <template v-else>
      <el-card v-if="!team" class="page-card">
        <template #header>加入队伍</template>
        <el-form inline @submit.prevent>
          <el-form-item label="邀请码">
            <el-input v-model="code" placeholder="请输入教练提供的邀请码" style="width:260px" />
          </el-form-item>
          <el-button type="primary" @click="onJoin">加入</el-button>
        </el-form>
      </el-card>

      <template v-else>
        <el-card class="page-card">
          <template #header>我的队伍</template>
          <el-descriptions :column="1" border>
            <el-descriptions-item label="队伍名称">{{ team.name }}</el-descriptions-item>
            <el-descriptions-item label="我的位置">
              <el-select v-model="position" placeholder="选择位置" style="width:160px">
                <el-option v-for="(v, k) in positionMap" :key="k" :label="v" :value="k" />
              </el-select>
              <el-button type="primary" style="margin-left:12px" @click="onSavePosition">保存</el-button>
            </el-descriptions-item>
          </el-descriptions>
        </el-card>
        <el-button type="danger" plain @click="onLeave">退出队伍</el-button>
      </template>
    </template>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import {
  createTeam, getMyTeam, joinTeam, leaveTeam, listMembers,
  regenerateCode, removeMember, setMyPosition,
} from '@/api/team'
import type { Team, TeamMember } from '@/types'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const team = ref<Team | null>(null)
const members = ref<TeamMember[]>([])
const teamName = ref('')
const code = ref('')
const position = ref<string | null>(null)

const positionMap = { top: '上单', jungle: '打野', mid: '中单', adc: '下路', support: '辅助' }
function positionText(p: string | null) {
  return p ? positionMap[p as keyof typeof positionMap] : '未设置'
}

async function refresh() {
  const { data } = await getMyTeam()
  team.value = data
  if (data && auth.isCoach) {
    members.value = (await listMembers(data.id)).data
  }
}

onMounted(refresh)

async function onCreate() {
  if (!teamName.value.trim()) return ElMessage.warning('请输入队伍名称')
  await createTeam(teamName.value.trim())
  ElMessage.success('队伍创建成功')
  await refresh()
}

async function onJoin() {
  if (!code.value.trim()) return ElMessage.warning('请输入邀请码')
  await joinTeam(code.value.trim())
  ElMessage.success('加入成功')
  await refresh()
}

async function onRegenerate() {
  if (!team.value) return
  const { data } = await regenerateCode(team.value.id)
  team.value = data
  ElMessage.success('邀请码已更新')
}

async function onRemove(row: TeamMember) {
  if (!team.value) return
  await ElMessageBox.confirm(`确定移除队员 ${row.username}？`, '确认', { type: 'warning' })
  await removeMember(team.value.id, row.id)
  ElMessage.success('已移除')
  await refresh()
}

async function onSavePosition() {
  await setMyPosition(position.value)
  ElMessage.success('位置已保存')
}

async function onLeave() {
  if (!team.value) return
  await ElMessageBox.confirm('确定退出当前队伍？', '确认', { type: 'warning' })
  await leaveTeam(team.value.id)
  ElMessage.success('已退出')
  await refresh()
}
</script>
