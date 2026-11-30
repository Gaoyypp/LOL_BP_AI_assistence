import request from './request'
import type { Team, TeamMember } from '@/types'

export function createTeam(name: string) {
  return request.post<Team>('/teams', { name })
}

export function getMyTeam() {
  return request.get<Team | null>('/teams/my')
}

export function joinTeam(invite_code: string) {
  return request.post<Team>('/teams/join', { invite_code })
}

export function regenerateCode(teamId: number) {
  return request.post<Team>(`/teams/${teamId}/invite-code/regenerate`)
}

export function listMembers(teamId: number) {
  return request.get<TeamMember[]>(`/teams/${teamId}/members`)
}

export function removeMember(teamId: number, memberId: number) {
  return request.delete(`/teams/${teamId}/members/${memberId}`)
}

export function setMyPosition(position: string | null) {
  return request.put('/teams/members/me', { position })
}

export function leaveTeam(teamId: number) {
  return request.post(`/teams/${teamId}/leave`)
}
