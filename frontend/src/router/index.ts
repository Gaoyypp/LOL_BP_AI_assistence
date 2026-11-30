import { createRouter, createWebHistory, type RouteRecordRaw } from 'vue-router'

const routes: RouteRecordRaw[] = [
  { path: '/login', name: 'login', component: () => import('@/views/Login.vue'), meta: { public: true } },
  { path: '/register', name: 'register', component: () => import('@/views/Register.vue'), meta: { public: true } },
  {
    path: '/',
    component: () => import('@/layout/MainLayout.vue'),
    children: [
      { path: '', name: 'dashboard', component: () => import('@/views/Dashboard.vue') },
      { path: 'team', name: 'team', component: () => import('@/views/team/TeamManage.vue') },
      { path: 'pool/me', name: 'my-pool', component: () => import('@/views/pool/MyPool.vue') },
      { path: 'pool/team', name: 'team-pool', component: () => import('@/views/pool/TeamPool.vue') },
      { path: 'bp', name: 'bp-list', component: () => import('@/views/bp/BpList.vue') },
      { path: 'bp/:id', name: 'bp-room', component: () => import('@/views/bp/BpRoom.vue') },
    ],
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to) => {
  const token = localStorage.getItem('token')
  if (!to.meta.public && !token) {
    return { name: 'login', query: { redirect: to.fullPath } }
  }
  if (to.meta.public && token) {
    return { name: 'dashboard' }
  }
  return true
})

export default router
