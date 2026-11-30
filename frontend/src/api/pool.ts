import request from './request'
import type { PoolEntry } from '@/types'

export function myPool() {
  return request.get<PoolEntry[]>('/pool/me')
}

export function addPool(hero_id: number, proficiency: number) {
  return request.post<PoolEntry>('/pool/me', { hero_id, proficiency })
}

export function updatePool(poolId: number, proficiency: number) {
  return request.put<PoolEntry>(`/pool/me/${poolId}`, { proficiency })
}

export function deletePool(poolId: number) {
  return request.delete(`/pool/me/${poolId}`)
}

export function teamPoolOverview(teamId: number) {
  return request.get<Record<string, unknown>>(`/pool/teams/${teamId}/overview`)
}
