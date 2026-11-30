// 与后端 app/services/bp_flow.py 保持一致
export const BP_FLOW: Array<{ side: 'blue' | 'red'; type: 'ban' | 'pick' }> = [
  { side: 'blue', type: 'ban' }, { side: 'red', type: 'ban' },
  { side: 'blue', type: 'ban' }, { side: 'red', type: 'ban' },
  { side: 'blue', type: 'ban' }, { side: 'red', type: 'ban' },
  { side: 'blue', type: 'pick' },
  { side: 'red', type: 'pick' }, { side: 'red', type: 'pick' },
  { side: 'blue', type: 'pick' }, { side: 'blue', type: 'pick' },
  { side: 'red', type: 'pick' },
  { side: 'red', type: 'ban' }, { side: 'blue', type: 'ban' },
  { side: 'red', type: 'ban' }, { side: 'blue', type: 'ban' },
  { side: 'blue', type: 'pick' },
  { side: 'red', type: 'pick' }, { side: 'red', type: 'pick' },
  { side: 'blue', type: 'pick' },
]

export const TOTAL_STEPS = BP_FLOW.length

// 棋盘分区：每方按阶段分组的槽位 step
export const BOARD_SLOTS: Record<'blue' | 'red', {
  ban1: number[]
  pick1: number[]
  ban2: number[]
  pick2: number[]
}> = {
  blue: { ban1: [0, 2, 4], pick1: [6, 9, 10], ban2: [13, 15], pick2: [16, 19] },
  red: { ban1: [1, 3, 5], pick1: [7, 8, 11], ban2: [12, 14], pick2: [17, 18] },
}
