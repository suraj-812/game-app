import React, { useEffect } from 'react';
import {
  View,
  Text,
  StyleSheet,
  ScrollView,
  TouchableOpacity,
  RefreshControl,
} from 'react-native';
import { LinearGradient } from 'expo-linear-gradient';
import { useAuthStore } from '../../store/authStore';
import { useRouter } from 'expo-router';
import { calcLevel, calcXpToNext, calcLevelProgress, SKILL_PATHS, BADGES } from '../../constants/data';

export default function DashboardScreen() {
  const router = useRouter();
  const { user, updateUser } = useAuthStore();
  const [refreshing, setRefreshing] = React.useState(false);

  const level = user ? calcLevel(user.xp) : 1;
  const xpToNext = calcXpToNext(level);
  const levelProgress = user ? calcLevelProgress(user.xp, level) : 0;

  const onRefresh = async () => {
    setRefreshing(true);
    // Fetch latest user data
    setTimeout(() => setRefreshing(false), 1000);
  };

  if (!user) return null;

  return (
    <LinearGradient
      colors={['#0a0a20', '#1a1a40', '#2a1a50']}
      style={styles.container}
    >
      <ScrollView
        style={styles.scrollView}
        contentContainerStyle={styles.content}
        refreshControl={
          <RefreshControl refreshing={refreshing} onRefresh={onRefresh} tintColor="#7c3aed" />
        }
      >
        {/* Hero Section */}
        <View style={styles.hero}>
          <View style={styles.avatarContainer}>
            <Text style={styles.avatarEmoji}>🧙‍♂️</Text>
            <View style={styles.levelBadge}>
              <Text style={styles.levelText}>Level {level}</Text>
            </View>
          </View>
          <Text style={styles.greeting}>Greeting, {user.username}!</Text>
          <Text style={styles.subtitle}>
            {user.totalQuestsCompleted === 0
              ? 'Your destiny is unwritten. Begin your quest!'
              : `You have conquered ${user.totalQuestsCompleted} quests!`}
          </Text>
        </View>

        {/* Stats Grid */}
        <View style={styles.statsGrid}>
          <View style={styles.statCard}>
            <Text style={styles.statLabel}>XP</Text>
            <Text style={styles.statValue}>{user.xp.toLocaleString()}</Text>
            <View style={styles.progressBar}>
              <View style={[styles.progressFill, { width: `${levelProgress}%` }]} />
            </View>
            <Text style={styles.statSubtext}>{xpToNext} to next level</Text>
          </View>

          <View style={styles.statCard}>
            <Text style={styles.statLabel}>Gold</Text>
            <Text style={styles.statValue}>{user.coins}</Text>
            <Text style={styles.statSubtext}>🪙 Currency</Text>
          </View>

          <View style={styles.statCard}>
            <Text style={styles.statLabel}>Stamina</Text>
            <Text style={styles.statValue}>{user.energy} / {user.maxEnergy}</Text>
            <Text style={styles.statSubtext}>⚡ Energy</Text>
          </View>

          <View style={styles.statCard}>
            <Text style={styles.statLabel}>Streak</Text>
            <Text style={styles.statValue}>{user.streak} 🔥</Text>
            <Text style={styles.statSubtext}>Day streak</Text>
          </View>
        </View>

        {/* Skill Paths */}
        <View style={styles.section}>
          <Text style={styles.sectionTitle}>Choose Your Path</Text>
          {SKILL_PATHS.map((path) => (
            <TouchableOpacity
              key={path.id}
              style={[styles.pathCard, { borderColor: path.color }]}
              onPress={() => router.push('/quests')}
            >
              <Text style={styles.pathIcon}>{path.icon}</Text>
              <View style={styles.pathInfo}>
                <Text style={styles.pathName}>{path.name}</Text>
                <Text style={styles.pathDescription}>{path.description}</Text>
              </View>
            </TouchableOpacity>
          ))}
        </View>

        {/* Badges */}
        {user.earnedBadges && user.earnedBadges.length > 0 && (
          <View style={styles.section}>
            <Text style={styles.sectionTitle}>Earned Badges</Text>
            <View style={styles.badgesContainer}>
              {BADGES.filter(b => user.earnedBadges.includes(b.id)).map((badge) => (
                <View key={badge.id} style={styles.badge}>
                  <Text style={styles.badgeIcon}>{badge.icon}</Text>
                  <Text style={styles.badgeName}>{badge.name}</Text>
                </View>
              ))}
            </View>
          </View>
        )}
      </ScrollView>
    </LinearGradient>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  scrollView: {
    flex: 1,
  },
  content: {
    padding: 20,
    paddingTop: 60,
  },
  hero: {
    alignItems: 'center',
    marginBottom: 32,
    backgroundColor: 'rgba(10, 10, 32, 0.6)',
    borderRadius: 24,
    padding: 24,
    borderWidth: 1,
    borderColor: 'rgba(124, 58, 237, 0.3)',
  },
  avatarContainer: {
    position: 'relative',
    marginBottom: 16,
  },
  avatarEmoji: {
    fontSize: 80,
  },
  levelBadge: {
    position: 'absolute',
    bottom: -8,
    left: '50%',
    marginLeft: -30,
    backgroundColor: '#7c3aed',
    paddingHorizontal: 12,
    paddingVertical: 4,
    borderRadius: 12,
    borderWidth: 2,
    borderColor: '#fff',
  },
  levelText: {
    color: '#fff',
    fontSize: 12,
    fontWeight: 'bold',
  },
  greeting: {
    fontSize: 28,
    fontWeight: 'bold',
    color: '#fff',
    marginBottom: 8,
    textAlign: 'center',
  },
  subtitle: {
    fontSize: 14,
    color: '#9ca3af',
    textAlign: 'center',
    lineHeight: 20,
  },
  statsGrid: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    justifyContent: 'space-between',
    marginBottom: 32,
  },
  statCard: {
    width: '48%',
    backgroundColor: 'rgba(16, 16, 37, 0.8)',
    borderRadius: 16,
    padding: 16,
    marginBottom: 16,
    borderWidth: 1,
    borderColor: 'rgba(255, 255, 255, 0.1)',
  },
  statLabel: {
    fontSize: 12,
    color: '#7c3aed',
    fontWeight: 'bold',
    textTransform: 'uppercase',
    letterSpacing: 1,
    marginBottom: 8,
  },
  statValue: {
    fontSize: 24,
    fontWeight: 'bold',
    color: '#fff',
    marginBottom: 4,
  },
  statSubtext: {
    fontSize: 12,
    color: '#666',
  },
  progressBar: {
    height: 4,
    backgroundColor: 'rgba(124, 58, 237, 0.2)',
    borderRadius: 2,
    marginVertical: 8,
    overflow: 'hidden',
  },
  progressFill: {
    height: '100%',
    backgroundColor: '#7c3aed',
  },
  section: {
    marginBottom: 32,
  },
  sectionTitle: {
    fontSize: 20,
    fontWeight: 'bold',
    color: '#fff',
    marginBottom: 16,
    textTransform: 'uppercase',
    letterSpacing: 1,
  },
  pathCard: {
    flexDirection: 'row',
    alignItems: 'center',
    backgroundColor: 'rgba(16, 16, 37, 0.8)',
    borderRadius: 16,
    padding: 16,
    marginBottom: 12,
    borderWidth: 2,
  },
  pathIcon: {
    fontSize: 40,
    marginRight: 16,
  },
  pathInfo: {
    flex: 1,
  },
  pathName: {
    fontSize: 18,
    fontWeight: 'bold',
    color: '#fff',
    marginBottom: 4,
  },
  pathDescription: {
    fontSize: 14,
    color: '#9ca3af',
  },
  badgesContainer: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    gap: 12,
  },
  badge: {
    backgroundColor: 'rgba(16, 16, 37, 0.8)',
    borderRadius: 12,
    padding: 12,
    alignItems: 'center',
    borderWidth: 1,
    borderColor: 'rgba(124, 58, 237, 0.3)',
    minWidth: 80,
  },
  badgeIcon: {
    fontSize: 32,
    marginBottom: 4,
  },
  badgeName: {
    fontSize: 10,
    color: '#fff',
    textAlign: 'center',
  },
});