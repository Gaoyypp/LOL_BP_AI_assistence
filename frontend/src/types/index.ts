export interface User {
  id: number
  username: string
  role: 'coach' | 'player'
  display_name: string | null
}

export interface Hero {
  id: number
  hero_key: string
  name_en: string
  name_cn: string | null
  title: string | null
  roles: string[] | null
  positions: string[] | null
  square_image_url: string | null
}

export interface Team {
  id: number
  name: string
  coach_id: number
  invite_code: string
}

export interface TeamMember {
  id: number
  user_id: number
  position: string | null
  username: string
  display_name: string | null
}

export interface PoolEntry {
  id: number
  hero_id: number
  team_id: number
  proficiency: number
  hero: Hero
}

export interface BPAction {
  step_index: number
  side: 'blue' | 'red'
  action_type: 'ban' | 'pick'
  hero_id: number
  is_external: boolean
  hero: Hero
}

export interface BPRoom {
  id: number
  team_id: number
  opponent_name: string | null
  own_side: 'blue' | 'red'
  status: 'in_progress' | 'completed'
  current_step: number
  created_at: string
  completed_at: string | null
  actions: BPAction[]
}

export interface Suggestion {
  internal: Hero[]
  external: Hero[]
}
