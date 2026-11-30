<template>
  <el-container class="layout">
    <el-aside width="220px" class="aside">
      <div class="logo">LOL BP AI 助手</div>
      <el-menu :default-active="route.path" router background-color="#0b1220" text-color="#cbd5e1"
        active-text-color="#38bdf8">
        <el-menu-item index="/">
          <el-icon><HomeFilled /></el-icon><span>首页</span>
        </el-menu-item>
        <el-menu-item v-if="auth.isCoach" index="/team">
          <el-icon><User /></el-icon><span>队伍管理</span>
        </el-menu-item>
        <el-menu-item v-if="!auth.isCoach" index="/pool/me">
          <el-icon><Star /></el-icon><span>我的英雄池</span>
        </el-menu-item>
        <el-menu-item index="/pool/team">
          <el-icon><Grid /></el-icon><span>全队英雄池</span>
        </el-menu-item>
        <el-menu-item index="/bp">
          <el-icon><Trophy /></el-icon><span>BP 房间</span>
        </el-menu-item>
      </el-menu>
    </el-aside>
    <el-container>
      <el-header class="header">
        <div></div>
        <el-dropdown @command="onCommand">
          <span class="user-info">
            {{ auth.user?.display_name || auth.user?.username }}
            <el-tag size="small" :type="auth.isCoach ? 'warning' : 'success'">
              {{ auth.isCoach ? '教练' : '队员' }}
            </el-tag>
            <el-icon><ArrowDown /></el-icon>
          </span>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item command="logout">退出登录</el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
      </el-header>
      <el-main class="main">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const route = useRoute()
const router = useRouter()

onMounted(() => auth.loadUser())

function onCommand(command: string) {
  if (command === 'logout') {
    auth.logout()
    router.push('/login')
  }
}
</script>

<style scoped>
.layout {
  height: 100%;
}
.aside {
  background: #0b1220;
  color: #e2e8f0;
}
.logo {
  height: 60px;
  line-height: 60px;
  text-align: center;
  color: #38bdf8;
  font-weight: bold;
  font-size: 16px;
  border-bottom: 1px solid #1e293b;
}
.header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: #111c33;
  border-bottom: 1px solid #1e293b;
}
.user-info {
  color: #e2e8f0;
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
}
.main {
  background: #0f172a;
  color: #e2e8f0;
}
:deep(.el-menu) {
  border-right: none;
}
</style>
