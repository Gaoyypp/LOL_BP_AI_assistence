import request from './request'
import type { Hero } from '@/types'

export function listHeroes(search?: string) {
  return request.get<Hero[]>('/heroes', { params: { search: search || undefined } })
}

export function syncHeroes() {
  return request.post<{ version: string; created: number; updated: number }>('/heroes/sync')
}
