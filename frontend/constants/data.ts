export const AVATARS = [
  { id: 'warrior', emoji: '🧙‍♂️', name: 'Warrior' },
  { id: 'mage', emoji: '🧙‍♀️', name: 'Mage' },
  { id: 'knight', emoji: '⚔️', name: 'Knight' },
  { id: 'ninja', emoji: '🥷', name: 'Ninja' },
  { id: 'wizard', emoji: '🧙', name: 'Wizard' },
  { id: 'archer', emoji: '🏹', name: 'Archer' },
];

export const SKILL_PATHS = [
  {
    id: 'webdev',
    name: 'Web Development',
    icon: '💻',
    color: '#7c3aed',
    description: 'Master HTML, CSS, JavaScript and React',
  },
  {
    id: 'dsa',
    name: 'Data Structures',
    icon: '🏛️',
    color: '#3b82f6',
    description: 'Learn algorithms and data structures',
  },
  {
    id: 'mathematics',
    name: 'Mathematics',
    icon: '🔢',
    color: '#10b981',
    description: 'Calculus, Algebra, and more',
  },
  {
    id: 'agenticai',
    name: 'Agentic AI',
    icon: '🤖',
    color: '#f59e0b',
    description: 'AI Agents and Machine Learning',
  },
];

export const BADGES = [
  { id: 'streak_3', name: 'Persistent', icon: '🔥', description: '3 day streak' },
  { id: 'streak_7', name: 'Dedicated', icon: '⚡', description: '7 day streak' },
  { id: 'streak_30', name: 'Legend', icon: '👑', description: '30 day streak' },
  { id: 'xp_1000', name: 'Rising Star', icon: '⭐', description: '1000 XP earned' },
  { id: 'xp_5000', name: 'Champion', icon: '🏆', description: '5000 XP earned' },
  { id: 'battles_10', name: 'Battle Master', icon: '⚔️', description: '10 battles won' },
  { id: 'quests_10', name: 'Quest Slayer', icon: '🗺️', description: '10 quests completed' },
];

export const calcLevel = (xp: number): number => {
  if (xp < 100) return 1;
  return Math.floor(Math.sqrt(xp / 100)) + 1;
};

export const calcXpToNext = (level: number): number => {
  const nextLevel = level + 1;
  return (nextLevel - 1) ** 2 * 100;
};

export const calcLevelProgress = (xp: number, level: number): number => {
  const currentLevelXp = (level - 1) ** 2 * 100;
  const nextLevelXp = level ** 2 * 100;
  const xpInLevel = xp - currentLevelXp;
  const xpNeeded = nextLevelXp - currentLevelXp;
  if (xpNeeded === 0) return 100;
  return Math.max(0, Math.min(100, (xpInLevel / xpNeeded) * 100));
};