import request from './request'
import type { User } from '@/types'

export interface RegisterPayload {
  username: string
  password: string
  role: 'coach' | 'player'
  display_name?: string
}

export function login(username: string, password: string) {
  return request.post<{ access_token: string }>('/auth/login', { username, password })
}

export function register(payload: RegisterPayload) {
  return request.post<User>('/auth/register', payload)
}

export function fetchMe() {
  return request.get<User>('/auth/me')
}
