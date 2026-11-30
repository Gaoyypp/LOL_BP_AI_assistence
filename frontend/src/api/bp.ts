import request from './request'
import type { BPRoom, Suggestion } from '@/types'

export function createRoom(opponent_name: string, own_side: 'blue' | 'red') {
  return request.post<BPRoom>('/bp/rooms', { opponent_name, own_side })
}

export function listRooms() {
  return request.get<BPRoom[]>('/bp/rooms')
}

export function getRoom(roomId: number) {
  return request.get<BPRoom>(`/bp/rooms/${roomId}`)
}

export function applyAction(roomId: number, hero_id: number, is_external: boolean) {
  return request.post<BPRoom>(`/bp/rooms/${roomId}/actions`, { hero_id, is_external })
}

export function getSuggestions(roomId: number) {
  return request.get<Suggestion>(`/bp/rooms/${roomId}/suggestions`)
}

export function getAiRecommend(roomId: number) {
  return request.post<{ content: string }>(`/ai/bp/rooms/${roomId}/recommend`)
}

export function getAiLineup(roomId: number) {
  return request.post<{ content: string }>(`/ai/bp/rooms/${roomId}/lineup`)
}

export function getPlayerStyle(userId: number) {
  return request.post<{ content: string }>(`/ai/players/${userId}/style`)
}
