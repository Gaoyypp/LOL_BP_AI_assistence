import { defineStore } from 'pinia'
import { fetchMe, login as loginApi } from '@/api/auth'
import type { User } from '@/types'

interface AuthState {
  token: string
  user: User | null
}

export const useAuthStore = defineStore('auth', {
  state: (): AuthState => ({
    token: localStorage.getItem('token') || '',
    user: null,
  }),
  getters: {
    isCoach: (state) => state.user?.role === 'coach',
    isLoggedIn: (state) => !!state.token,
  },
  actions: {
    async login(username: string, password: string) {
      const { data } = await loginApi(username, password)
      this.token = data.access_token
      localStorage.setItem('token', data.access_token)
      await this.loadUser()
    },
    async loadUser() {
      if (!this.token) return
      const { data } = await fetchMe()
      this.user = data
    },
    logout() {
      this.token = ''
      this.user = null
      localStorage.removeItem('token')
    },
  },
})
