<template>
  <section class="practice-hub">
    <!-- Top Header Card: Title, Portal Badge, Inline Progress & Continue Button -->
    <header class="hub-header card">
      <div class="hub-title-block">
        <div class="title-row">
          <h1>Practice Sessions</h1>
          <span class="portal-chip">Infosys Prep Portal</span>
        </div>
        <p class="hub-subtitle">
          Structured preparation tracks separated by Infosys recruitment roles, coding tasks, and interview rounds.
        </p>
      </div>

      <!-- Quick Track Progress & Continue Button -->
      <div v-if="currentTrack !== 'interview' && currentProblems.length" class="hub-metric-block">
        <div class="completion-pill">
          <div class="completion-meta">
            <span class="completion-label">Track Progress</span>
            <span class="completion-count"><strong>{{ solvedCount }}</strong> / {{ currentProblems.length }}</span>
            <span class="completion-pct">({{ progressPercent }}%)</span>
          </div>
          <div class="progress-bar-track">
            <div class="progress-bar-fill" :style="{ width: `${progressPercent}%` }"></div>
          </div>
        </div>

        <button
          v-if="nextUnsolvedProblemId"
          class="continue-action-btn"
          title="Continue to next unsolved problem"
          @click="continuePractice"
        >
          <span>Continue Practice</span>
          <span class="btn-arrow">&rarr;</span>
        </button>
      </div>
    </header>

    <!-- Error Notice / Login prompt -->
    <div v-if="error" class="access-notice card">
      <p>{{ error }}</p>
      <router-link to="/login" class="btn">Log in or create an account</router-link>
    </div>

    <template v-else>
      <!-- Modern Sleek Segmented Pill Navigation Tabs -->
      <nav class="tracks-nav-bar" aria-label="Preparation Tracks">
        <button
          v-for="t in tracks"
          :key="t.id"
          class="track-nav-btn"
          :class="{ active: currentTrack === t.id, isUserGoal: isUserTargetTrack(t.title) }"
          @click="selectTrack(t.id)"
        >
          <span class="track-tab-icon">{{ t.icon }}</span>
          <span class="track-tab-name">{{ t.title }}</span>
          <span class="track-tab-badge">{{ getTrackCount(t.id) }}</span>
          <span v-if="isUserTargetTrack(t.title)" class="goal-star" title="Your Target Role Goal">🎯 Goal</span>
        </button>
      </nav>

      <!-- Compact 36px Track Context Strip -->
      <div v-if="activeTrackConfig" class="track-info-strip">
        <div class="strip-context">
          <span class="strip-tier-badge">{{ activeTrackConfig.badge }}</span>
          <span class="strip-role-title">{{ activeTrackConfig.role }}</span>
          <span class="strip-dot">&bull;</span>
          <span class="strip-desc-text">{{ activeTrackConfig.description }}</span>
        </div>
        <div v-if="currentTrack !== 'interview' && currentProblems.length" class="strip-metrics">
          <span class="metric-item"><strong>{{ trackStats.total }}</strong> Total</span>
          <span class="metric-item chip-easy">Easy: <strong>{{ trackStats.easy }}</strong></span>
          <span class="metric-item chip-med">Medium: <strong>{{ trackStats.medium }}</strong></span>
          <span v-if="trackStats.hard" class="metric-item chip-hard">Hard: <strong>{{ trackStats.hard }}</strong></span>
          <span v-if="trackStats.advanced" class="metric-item chip-hard">Advanced: <strong>{{ trackStats.advanced }}</strong></span>
        </div>
      </div>

      <!-- VIEW 1: Coding Practice Tasks (SE, DSE, SP, or All) -->
      <section v-if="currentTrack !== 'interview'" class="session-section">
        <!-- Unified Filter & Search Toolbar -->
        <div class="unified-toolbar card">
          <div class="search-field">
            <span class="search-lens">🔍</span>
            <input
              v-model.trim="searchQuery"
              type="text"
              placeholder="Search by problem title, topic, or DSA pattern..."
              aria-label="Search problems"
            />
            <button v-if="searchQuery" class="clear-search-btn" title="Clear search" @click="searchQuery = ''">&times;</button>
          </div>

          <div class="filter-controls-group">
            <!-- DSA Pattern Select -->
            <label class="filter-dropdown-pill">
              <span class="filter-prefix">Pattern:</span>
              <select v-model="selectedPattern" aria-label="Filter by pattern">
                <option value="">All patterns ({{ availablePatterns.length }})</option>
                <option v-for="pattern in availablePatterns" :key="pattern" :value="pattern">{{ pattern }}</option>
              </select>
            </label>

            <!-- Difficulty Select -->
            <label class="filter-dropdown-pill">
              <span class="filter-prefix">Difficulty:</span>
              <select v-model="selectedDifficulty" aria-label="Filter by difficulty">
                <option value="">All difficulties</option>
                <option value="easy">Easy</option>
                <option value="medium">Medium</option>
                <option value="hard">Hard</option>
                <option value="advanced">Advanced</option>
              </select>
            </label>

            <!-- Status Select -->
            <label class="filter-dropdown-pill">
              <span class="filter-prefix">Status:</span>
              <select v-model="selectedStatus" aria-label="Filter by status">
                <option value="">All status</option>
                <option value="solved">Solved ({{ solvedCount }})</option>
                <option value="unsolved">Unsolved ({{ currentProblems.length - solvedCount }})</option>
                <option value="attempted">Attempted</option>
              </select>
            </label>

            <!-- Reset Filters -->
            <button
              v-if="searchQuery || selectedPattern || selectedDifficulty || selectedStatus"
              class="reset-filters-btn"
              title="Reset all filters"
              @click="resetFilters"
            >
              Reset
            </button>
          </div>
        </div>

        <!-- Problem Count Meta Bar -->
        <div class="table-results-summary">
          <p class="summary-text">
            Showing <strong>{{ filteredProblems.length }}</strong> of {{ currentProblems.length }} practice tasks
          </p>
          <span v-if="searchQuery || selectedPattern || selectedDifficulty || selectedStatus" class="active-filter-badge">
            Filters Active
          </span>
        </div>

        <!-- High-Density, Perfectly Aligned Problem Table -->
        <div v-if="loading" class="loading-state card">
          <div class="spinner"></div>
          <p>Loading practice tasks…</p>
        </div>

        <div v-else-if="filteredProblems.length" class="problems-table card">
          <!-- Table Header -->
          <div class="table-header-row">
            <div class="th-col col-status">Status</div>
            <div class="th-col col-id">#</div>
            <div class="th-col col-title">Problem & Topic</div>
            <div class="th-col col-pattern">DSA Pattern</div>
            <div class="th-col col-difficulty">Difficulty</div>
            <div class="th-col col-action">Action</div>
          </div>

          <!-- Problem Rows -->
          <div
            v-for="p in filteredProblems"
            :key="p.id"
            class="problem-table-row"
            :class="{ isSolved: p.is_solved, isAttempted: p.attempts > 0 && !p.is_solved }"
          >
            <!-- Status Col -->
            <div class="td-col col-status">
              <span v-if="p.is_solved" class="status-circle solved" title="Solved">✓</span>
              <span v-else-if="p.attempts > 0" class="status-circle attempted" title="Attempted">⏱</span>
              <span v-else class="status-circle unsolved" title="Unsolved">○</span>
            </div>

            <!-- ID Col -->
            <div class="td-col col-id">
              <span class="problem-id-num">#{{ p.id }}</span>
            </div>

            <!-- Title & Topic Col -->
            <div class="td-col col-title">
              <router-link :to="`/problems/${p.id}`" class="problem-title-link">
                {{ p.title }}
              </router-link>
              <div class="problem-tag-meta">
                <span class="topic-chip">{{ p.topic }}</span>
                <span v-if="p.attempts > 0" class="attempts-chip">
                  {{ p.attempts }} {{ p.attempts === 1 ? 'attempt' : 'attempts' }}
                </span>
              </div>
            </div>

            <!-- Pattern Col -->
            <div class="td-col col-pattern">
              <span v-if="p.pattern" class="pattern-badge">{{ p.pattern }}</span>
              <span v-else class="empty-pattern">&mdash;</span>
            </div>

            <!-- Difficulty Col -->
            <div class="td-col col-difficulty">
              <span class="difficulty-tag" :class="p.difficulty">{{ p.difficulty }}</span>
            </div>

            <!-- Action Col -->
            <div class="td-col col-action">
              <router-link
                :to="`/problems/${p.id}`"
                class="solve-action-btn"
                :class="{ solved: p.is_solved }"
              >
                <span>{{ p.is_solved ? 'Review' : p.attempts > 0 ? 'Resume' : 'Solve' }}</span>
                <span class="arrow">&rarr;</span>
              </router-link>
            </div>
          </div>
        </div>

        <div v-else class="empty-state card">
          <p>No practice tasks match the selected filters.</p>
          <button class="primary-btn" @click="resetFilters">Clear all filters</button>
        </div>
      </section>

      <!-- VIEW 2: Interview Tasks Session (Round 2) -->
      <section v-else class="session-section interview-section">
        <!-- Sub-round Domain Tabs -->
        <nav class="interview-domains-bar" role="tablist">
          <button
            v-for="tab in interviewTabs"
            :key="tab.id"
            class="domain-tab-btn"
            :class="{ active: selectedInterviewRound === tab.id }"
            role="tab"
            @click="selectedInterviewRound = tab.id"
          >
            <span class="tab-icon">{{ tab.icon }}</span>
            <span class="tab-label">{{ tab.label }}</span>
            <span class="tab-count-pill">{{ getInterviewRoundCount(tab.id) }}</span>
          </button>
        </nav>

        <!-- Interview Search & Category Toolbar -->
        <div class="unified-toolbar card">
          <div class="search-field">
            <span class="search-lens">🔍</span>
            <input
              v-model.trim="interviewSearch"
              type="text"
              placeholder="Search interview questions by keywords or answers..."
              aria-label="Search interview questions"
            />
            <button v-if="interviewSearch" class="clear-search-btn" title="Clear search" @click="interviewSearch = ''">&times;</button>
          </div>

          <div class="filter-controls-group">
            <label class="filter-dropdown-pill">
              <span class="filter-prefix">Category:</span>
              <select v-model="selectedInterviewCategory" aria-label="Filter interview by category">
                <option value="">All categories ({{ availableInterviewCategories.length }})</option>
                <option v-for="cat in availableInterviewCategories" :key="cat" :value="cat">{{ cat }}</option>
              </select>
            </label>

            <button
              v-if="interviewSearch || selectedInterviewCategory || selectedInterviewRound !== 'all'"
              class="reset-filters-btn"
              @click="resetInterviewFilters"
            >
              Reset
            </button>
          </div>
        </div>

        <!-- Interview Count Meta Bar -->
        <div class="table-results-summary">
          <p class="summary-text">
            Showing <strong>{{ filteredInterviewQuestions.length }}</strong> of {{ interviewQuestions.length }} interview questions
          </p>
        </div>

        <!-- Interview Questions List -->
        <div v-if="loadingInterview" class="loading-state card">
          <div class="spinner"></div>
          <p>Loading interview questions…</p>
        </div>

        <div v-else-if="filteredInterviewQuestions.length" class="interview-cards-list">
          <article
            v-for="iq in filteredInterviewQuestions"
            :key="iq.id"
            class="interview-qa-card card"
          >
            <div class="qa-header-row">
              <div class="qa-badges">
                <span class="round-chip">{{ iq.round }}</span>
                <span class="category-chip">{{ iq.category }}</span>
                <span class="difficulty-chip" :class="iq.difficulty">{{ iq.difficulty }}</span>
              </div>
              <span class="qa-index">#{{ iq.id }}</span>
            </div>

            <h3 class="qa-question-text">{{ iq.question }}</h3>

            <div class="qa-expand-container">
              <button
                type="button"
                class="qa-accordion-toggle"
                :class="{ active: expandedAnswers[iq.id] }"
                @click="toggleAnswer(iq.id)"
              >
                <span>💡 {{ expandedAnswers[iq.id] ? 'Hide Recommended Strategy & Answer' : 'View Recommended Answer & Strategy' }}</span>
                <span class="accordion-arrow">{{ expandedAnswers[iq.id] ? '▲' : '▼' }}</span>
              </button>

              <div v-if="expandedAnswers[iq.id]" class="qa-answer-drawer">
                <div class="drawer-header">
                  <strong>Model Answer Strategy & Talking Points</strong>
                </div>
                <p class="drawer-text">{{ iq.ideal_answer }}</p>
              </div>
            </div>
          </article>
        </div>

        <div v-else class="empty-state card">
          <p>No interview questions match your search or filter.</p>
          <button class="primary-btn" @click="resetInterviewFilters">Clear filters</button>
        </div>
      </section>
    </template>
  </section>
</template>

<script setup>
import { computed, onMounted, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { api } from '../services/api'

const route = useRoute()
const router = useRouter()

// Preparation Tracks Configuration
const tracks = [
  {
    id: 'se',
    title: 'Infosys SE Track',
    role: 'Systems Engineer',
    levelText: 'Beginner & Easy',
    badge: 'Core Assessment',
    icon: '🌱',
    description: 'Foundational problem solving covering Strings, Arrays, Basic Math, Logic, and Sets.',
    filter: { track: 'se' },
  },
  {
    id: 'dse',
    title: 'Infosys DSE Track',
    role: 'Digital Specialist Engineer',
    levelText: 'Intermediate',
    badge: 'Advanced Coding',
    icon: '⚡',
    description: 'Optimization & data structures: Hashing, Binary Search, Intervals, Sliding Window, and Stacks.',
    filter: { track: 'dse' },
  },
  {
    id: 'sp',
    title: 'Infosys SP Track',
    role: 'Specialist Programmer',
    levelText: 'Advanced',
    badge: 'Elite Tier',
    icon: '🔥',
    description: 'Complex algorithmic challenges: Dynamic Programming, Trees, Graphs, Heaps, and Trie.',
    filter: { track: 'sp' },
  },
  {
    id: 'interview',
    title: 'Interview Tasks',
    role: 'Round 2 Interview',
    levelText: 'Technical & HR',
    badge: 'Round 2 Prep',
    icon: '💼',
    description: 'Comprehensive interview questions & ideal answers across Technical, Project, HR, and Managerial domains.',
    filter: { type: 'interview' },
  },
  {
    id: 'all',
    title: 'All Coding Tasks',
    role: 'Full Question Bank',
    levelText: 'All Levels (1-4)',
    badge: 'Complete Bank',
    icon: '📚',
    description: 'Access the entire collection of 100 coding problems with customizable filters.',
    filter: { track: null },
  },
]

// State
const currentTrack = ref(route.query.track || 'se')
const currentProblems = ref([])
const error = ref('')
const loading = ref(false)
const userProfile = ref(null)

// Coding Filters
const searchQuery = ref('')
const selectedPattern = ref('')
const selectedDifficulty = ref('')
const selectedStatus = ref('')

// Interview State
const interviewQuestions = ref([])
const loadingInterview = ref(false)
const selectedInterviewRound = ref('all')
const selectedInterviewCategory = ref('')
const interviewSearch = ref('')
const expandedAnswers = ref({})

const interviewTabs = [
  { id: 'all', label: 'All Domains', icon: '📋' },
  { id: 'technical', label: 'Technical', icon: '💻' },
  { id: 'project', label: 'Project & Architecture', icon: '📐' },
  { id: 'hr', label: 'HR & Behavioral', icon: '🤝' },
  { id: 'managerial', label: 'Managerial', icon: '🎯' },
]

const activeTrackConfig = computed(() => tracks.find((t) => t.id === currentTrack.value) || tracks[0])

// Available patterns for current problems
const availablePatterns = computed(() => {
  return [...new Set(currentProblems.value.map((p) => p.pattern).filter(Boolean))].sort()
})

// Metrics for current track
const solvedCount = computed(() => currentProblems.value.filter((p) => p.is_solved).length)
const progressPercent = computed(() => {
  if (!currentProblems.value.length) return 0
  return Math.round((solvedCount.value / currentProblems.value.length) * 100)
})

const trackStats = computed(() => {
  const total = currentProblems.value.length
  const easy = currentProblems.value.filter((p) => p.difficulty === 'easy').length
  const medium = currentProblems.value.filter((p) => p.difficulty === 'medium').length
  const hard = currentProblems.value.filter((p) => p.difficulty === 'hard').length
  const advanced = currentProblems.value.filter((p) => p.difficulty === 'advanced').length
  return { total, easy, medium, hard, advanced }
})

const nextUnsolvedProblemId = computed(() => {
  const next = currentProblems.value.find((p) => !p.is_solved)
  return next ? next.id : currentProblems.value[0]?.id || null
})

// Filtered coding problems
const filteredProblems = computed(() => {
  let list = currentProblems.value
  if (searchQuery.value) {
    const q = searchQuery.value.toLowerCase()
    list = list.filter((p) => p.title.toLowerCase().includes(q) || p.topic.toLowerCase().includes(q) || (p.pattern && p.pattern.toLowerCase().includes(q)))
  }
  if (selectedPattern.value) {
    list = list.filter((p) => p.pattern === selectedPattern.value)
  }
  if (selectedDifficulty.value) {
    list = list.filter((p) => p.difficulty === selectedDifficulty.value)
  }
  if (selectedStatus.value) {
    if (selectedStatus.value === 'solved') {
      list = list.filter((p) => p.is_solved)
    } else if (selectedStatus.value === 'unsolved') {
      list = list.filter((p) => !p.is_solved)
    } else if (selectedStatus.value === 'attempted') {
      list = list.filter((p) => p.attempts > 0 && !p.is_solved)
    }
  }
  return list
})

// Interview categories
const availableInterviewCategories = computed(() => {
  let list = interviewQuestions.value
  if (selectedInterviewRound.value !== 'all') {
    list = list.filter((iq) => iq.round === selectedInterviewRound.value)
  }
  return [...new Set(list.map((iq) => iq.category).filter(Boolean))].sort()
})

// Filtered interview questions
const filteredInterviewQuestions = computed(() => {
  let list = interviewQuestions.value
  if (selectedInterviewRound.value !== 'all') {
    list = list.filter((iq) => iq.round === selectedInterviewRound.value)
  }
  if (selectedInterviewCategory.value) {
    list = list.filter((iq) => iq.category === selectedInterviewCategory.value)
  }
  if (interviewSearch.value) {
    const q = interviewSearch.value.toLowerCase()
    list = list.filter((iq) => iq.question.toLowerCase().includes(q) || iq.ideal_answer.toLowerCase().includes(q) || iq.category.toLowerCase().includes(q))
  }
  return list
})

function getTrackCount(trackId) {
  if (trackId === 'se') return 45
  if (trackId === 'dse') return 30
  if (trackId === 'sp') return 25
  if (trackId === 'interview') return 90
  return 100
}

function getInterviewRoundCount(roundId) {
  if (roundId === 'all') return interviewQuestions.value.length
  return interviewQuestions.value.filter((iq) => iq.round === roundId).length
}

function isUserTargetTrack(trackTitle) {
  if (!userProfile.value?.preparation_tracks) return false
  return userProfile.value.preparation_tracks.some((ut) => trackTitle.toLowerCase().includes(ut.toLowerCase()) || ut.toLowerCase().includes(trackTitle.toLowerCase()))
}

async function loadUserProfile() {
  try {
    const res = await api.get('/auth/me')
    userProfile.value = res.data
  } catch {
    // Non-fatal if unauthenticated
  }
}

async function loadProblemsForTrack(trackId) {
  loading.value = true
  error.value = ''
  try {
    const params = { round_slug: 'round-1' }
    if (trackId === 'se') params.track = 'se'
    else if (trackId === 'dse') params.track = 'dse'
    else if (trackId === 'sp') params.track = 'sp'

    const res = await api.get('/problems', { params })
    currentProblems.value = res.data
  } catch (err) {
    error.value = err.response?.data?.detail || 'Could not load practice tasks. Please log in.'
  } finally {
    loading.value = false
  }
}

async function loadInterviewQuestions() {
  if (interviewQuestions.value.length) return
  loadingInterview.value = true
  error.value = ''
  try {
    const res = await api.get('/problems/interview/questions')
    interviewQuestions.value = res.data
  } catch (err) {
    error.value = err.response?.data?.detail || 'Could not load interview questions.'
  } finally {
    loadingInterview.value = false
  }
}

function selectTrack(trackId) {
  currentTrack.value = trackId
  router.replace({ query: { track: trackId } })
  resetFilters()

  if (trackId === 'interview') {
    loadInterviewQuestions()
  } else {
    loadProblemsForTrack(trackId)
  }
}

function resetFilters() {
  searchQuery.value = ''
  selectedPattern.value = ''
  selectedDifficulty.value = ''
  selectedStatus.value = ''
}

function resetInterviewFilters() {
  interviewSearch.value = ''
  selectedInterviewCategory.value = ''
  selectedInterviewRound.value = 'all'
}

function toggleAnswer(id) {
  expandedAnswers.value[id] = !expandedAnswers.value[id]
}

function continuePractice() {
  if (nextUnsolvedProblemId.value) {
    router.push(`/problems/${nextUnsolvedProblemId.value}`)
  }
}

onMounted(async () => {
  await loadUserProfile()
  if (currentTrack.value === 'interview') {
    await loadInterviewQuestions()
  } else {
    await loadProblemsForTrack(currentTrack.value)
  }
})

watch(() => route.query.track, (newTrack) => {
  if (newTrack && newTrack !== currentTrack.value) {
    currentTrack.value = newTrack
    if (newTrack === 'interview') {
      loadInterviewQuestions()
    } else {
      loadProblemsForTrack(newTrack)
    }
  }
})
</script>

<style scoped>
.practice-hub {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

/* 1. Header Card */
.hub-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 22px;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  gap: 20px;
  flex-wrap: wrap;
}

.hub-title-block {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.title-row {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}

.hub-header h1 {
  margin: 0;
  font-size: 22px;
  font-weight: 800;
  color: #0f172a;
  letter-spacing: -0.02em;
}

.portal-chip {
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.5px;
  text-transform: uppercase;
  background: #ecfdf5;
  color: #065f46;
  border: 1px solid #a7f3d0;
  padding: 3px 8px;
  border-radius: 20px;
}

.hub-subtitle {
  margin: 0;
  font-size: 13px;
  color: #64748b;
  max-width: 650px;
  line-height: 1.4;
}

.hub-metric-block {
  display: flex;
  align-items: center;
  gap: 14px;
  flex-shrink: 0;
}

.completion-pill {
  display: flex;
  flex-direction: column;
  gap: 4px;
  min-width: 170px;
  background: #f8fafc;
  padding: 8px 12px;
  border-radius: 8px;
  border: 1px solid #e2e8f0;
}

.completion-meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 11px;
}

.completion-label {
  color: #64748b;
  font-weight: 600;
  text-transform: uppercase;
  font-size: 10px;
  letter-spacing: 0.5px;
}

.completion-count strong {
  color: #0f172a;
}

.completion-pct {
  color: #059669;
  font-weight: 700;
}

.progress-bar-track {
  height: 6px;
  background: #e2e8f0;
  border-radius: 3px;
  overflow: hidden;
}

.progress-bar-fill {
  height: 100%;
  background: #10b981;
  border-radius: 3px;
  transition: width 0.3s ease;
}

.continue-action-btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 10px 16px;
  border-radius: 8px;
  background: #0f172a;
  color: #ffffff;
  font-size: 13px;
  font-weight: 700;
  border: 0;
  cursor: pointer;
  transition: all 0.15s ease;
  white-space: nowrap;
}

.continue-action-btn:hover {
  background: #1e293b;
  transform: translateY(-1px);
}

.continue-action-btn .btn-arrow {
  font-size: 14px;
  transition: transform 0.15s ease;
}

.continue-action-btn:hover .btn-arrow {
  transform: translateX(3px);
}

/* 2. Sleek Segmented Pill Navigation Tabs */
.tracks-nav-bar {
  display: flex;
  gap: 6px;
  background: #e2e8f0;
  padding: 4px;
  border-radius: 10px;
  overflow-x: auto;
}

.track-nav-btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 8px 16px;
  border-radius: 7px;
  border: 0;
  background: transparent;
  color: #475569;
  font-size: 13px;
  font-weight: 700;
  cursor: pointer;
  white-space: nowrap;
  transition: all 0.15s ease;
  position: relative;
}

.track-nav-btn:hover {
  color: #0f172a;
  background: rgba(255, 255, 255, 0.6);
}

.track-nav-btn.active {
  background: #ffffff;
  color: #0f172a;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.08);
}

.track-tab-icon {
  font-size: 16px;
}

.track-tab-name {
  font-weight: 700;
}

.track-tab-badge {
  font-size: 11px;
  padding: 1px 7px;
  border-radius: 12px;
  background: #e2e8f0;
  color: #475569;
  font-weight: 800;
}

.track-nav-btn.active .track-tab-badge {
  background: #0f172a;
  color: #ffffff;
}

.goal-star {
  font-size: 10px;
  font-weight: 800;
  padding: 2px 6px;
  border-radius: 10px;
  background: #fef3c7;
  color: #92400e;
  border: 1px solid #fde68a;
}

/* 3. Compact Context Strip */
.track-info-strip {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 16px;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  gap: 16px;
  font-size: 12px;
  flex-wrap: wrap;
}

.strip-context {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}

.strip-tier-badge {
  font-size: 10px;
  font-weight: 800;
  letter-spacing: 0.5px;
  text-transform: uppercase;
  background: #0f172a;
  color: #ffffff;
  padding: 2px 6px;
  border-radius: 4px;
}

.strip-role-title {
  font-weight: 700;
  color: #0f172a;
}

.strip-dot {
  color: #94a3b8;
}

.strip-desc-text {
  color: #64748b;
}

.strip-metrics {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-shrink: 0;
}

.metric-item {
  font-size: 11px;
  font-weight: 600;
  padding: 2px 8px;
  border-radius: 12px;
  background: #f1f5f9;
  color: #475569;
}

.metric-item strong {
  color: #0f172a;
}

.metric-item.chip-easy {
  background: #ecfdf5;
  color: #065f46;
}

.metric-item.chip-med {
  background: #fffbeb;
  color: #92400e;
}

.metric-item.chip-hard {
  background: #fef2f2;
  color: #991b1b;
}

/* 4. Unified Toolbar */
.unified-toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 14px;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
  gap: 12px;
  flex-wrap: wrap;
}

.search-field {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 0 10px;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  background: #f8fafc;
  flex: 1;
  min-width: 260px;
  transition: all 0.15s ease;
}

.search-field:focus-within {
  background: #ffffff;
  border-color: #0f172a;
  box-shadow: 0 0 0 2px rgba(15, 23, 42, 0.05);
}

.search-lens {
  font-size: 13px;
  color: #94a3b8;
}

.search-field input {
  flex: 1;
  height: 34px;
  border: 0;
  background: transparent;
  font: inherit;
  font-size: 13px;
  color: #0f172a;
  outline: none;
}

.search-field input::placeholder {
  color: #94a3b8;
}

.clear-search-btn {
  background: transparent;
  border: 0;
  color: #94a3b8;
  font-size: 16px;
  cursor: pointer;
  padding: 2px 6px;
}

.clear-search-btn:hover {
  color: #0f172a;
}

.filter-controls-group {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}

.filter-dropdown-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: #f8fafc;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  padding: 0 8px;
  height: 36px;
  font-size: 12px;
  font-weight: 600;
  color: #475569;
}

.filter-prefix {
  font-size: 11px;
  color: #64748b;
  font-weight: 700;
}

.filter-dropdown-pill select {
  border: 0;
  background: transparent;
  color: #0f172a;
  font: inherit;
  font-size: 12px;
  font-weight: 600;
  outline: none;
  cursor: pointer;
  padding-right: 4px;
}

.reset-filters-btn {
  height: 36px;
  padding: 0 12px;
  border-radius: 6px;
  border: 1px dashed #cbd5e1;
  background: #ffffff;
  color: #0f172a;
  font-size: 12px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.15s ease;
}

.reset-filters-btn:hover {
  background: #f1f5f9;
  border-color: #94a3b8;
}

/* 5. Results Summary */
.table-results-summary {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 4px;
  font-size: 13px;
  color: #64748b;
}

.summary-text {
  margin: 0;
}

.summary-text strong {
  color: #0f172a;
}

.active-filter-badge {
  font-size: 11px;
  font-weight: 700;
  color: #0369a1;
  background: #e0f2fe;
  padding: 2px 8px;
  border-radius: 10px;
}

/* 6. High-Density Problem Table */
.problems-table {
  display: flex;
  flex-direction: column;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
  overflow: hidden;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
}

.table-header-row {
  display: grid;
  grid-template-columns: 44px 50px 1fr 180px 110px 100px;
  align-items: center;
  gap: 12px;
  padding: 10px 16px;
  background: #f8fafc;
  border-bottom: 1px solid #e2e8f0;
  font-size: 11px;
  font-weight: 700;
  color: #64748b;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.problem-table-row {
  display: grid;
  grid-template-columns: 44px 50px 1fr 180px 110px 100px;
  align-items: center;
  gap: 12px;
  padding: 12px 16px;
  border-bottom: 1px solid #f1f5f9;
  background: #ffffff;
  transition: background-color 0.12s ease;
}

.problem-table-row:last-child {
  border-bottom: 0;
}

.problem-table-row:hover {
  background: #f8fafc;
}

.problem-table-row.isSolved {
  background: #fafdfb;
}

.problem-table-row.isSolved:hover {
  background: #f0fdf4;
}

.td-col, .th-col {
  display: flex;
  align-items: center;
}

/* Column Styles */
.col-status {
  justify-content: center;
}

.status-circle {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  display: grid;
  place-items: center;
  font-size: 12px;
  font-weight: 800;
}

.status-circle.solved {
  background: #dcfce7;
  color: #15803d;
}

.status-circle.attempted {
  background: #fef3c7;
  color: #b45309;
}

.status-circle.unsolved {
  color: #cbd5e1;
  font-size: 14px;
}

.col-id {
  justify-content: flex-start;
}

.problem-id-num {
  font-size: 12px;
  font-weight: 700;
  color: #94a3b8;
  font-family: monospace;
}

.col-title {
  flex-direction: column;
  align-items: flex-start;
  gap: 3px;
  min-width: 0;
}

.problem-title-link {
  font-size: 14px;
  font-weight: 700;
  color: #0f172a;
  text-decoration: none;
  line-height: 1.3;
  transition: color 0.12s ease;
  word-break: break-word;
}

.problem-title-link:hover {
  color: #2563eb;
  text-decoration: underline;
}

.problem-tag-meta {
  display: flex;
  align-items: center;
  gap: 6px;
  flex-wrap: wrap;
}

.topic-chip {
  font-size: 11px;
  color: #64748b;
  text-transform: capitalize;
}

.attempts-chip {
  font-size: 10px;
  font-weight: 700;
  background: #fef3c7;
  color: #92400e;
  padding: 1px 6px;
  border-radius: 4px;
}

.col-pattern {
  justify-content: flex-start;
}

.pattern-badge {
  font-size: 11px;
  font-weight: 600;
  background: #f1f5f9;
  color: #334155;
  padding: 3px 8px;
  border-radius: 6px;
  border: 1px solid #e2e8f0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  max-width: 100%;
}

.empty-pattern {
  color: #cbd5e1;
  font-size: 12px;
}

.col-difficulty {
  justify-content: flex-start;
}

.difficulty-tag {
  font-size: 11px;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  padding: 3px 9px;
  border-radius: 12px;
}

.difficulty-tag.easy {
  background: #dcfce7;
  color: #15803d;
}

.difficulty-tag.medium {
  background: #fef3c7;
  color: #b45309;
}

.difficulty-tag.hard {
  background: #fee2e2;
  color: #b91c1c;
}
.difficulty-tag.advanced {
  background: #ede9fe;
  color: #5b21b6;
}

.col-action {
  justify-content: flex-end;
}

.solve-action-btn {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 6px 12px;
  border-radius: 6px;
  font-size: 12px;
  font-weight: 700;
  background: #0f172a;
  color: #ffffff;
  text-decoration: none;
  transition: all 0.15s ease;
  white-space: nowrap;
}

.solve-action-btn:hover {
  background: #1e293b;
  transform: translateY(-1px);
}

.solve-action-btn.solved {
  background: #f1f5f9;
  color: #0f172a;
  border: 1px solid #cbd5e1;
}

.solve-action-btn.solved:hover {
  background: #e2e8f0;
}

.solve-action-btn .arrow {
  font-size: 12px;
  transition: transform 0.15s ease;
}

.solve-action-btn:hover .arrow {
  transform: translateX(2px);
}

/* 7. Interview Mode Layout */
.interview-section {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.interview-domains-bar {
  display: flex;
  gap: 8px;
  overflow-x: auto;
  padding-bottom: 2px;
}

.domain-tab-btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 8px 14px;
  border-radius: 8px;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  color: #475569;
  font-size: 13px;
  font-weight: 700;
  cursor: pointer;
  white-space: nowrap;
  transition: all 0.15s ease;
}

.domain-tab-btn:hover {
  border-color: #0f172a;
  color: #0f172a;
}

.domain-tab-btn.active {
  background: #0f172a;
  border-color: #0f172a;
  color: #ffffff;
}

.tab-count-pill {
  font-size: 11px;
  padding: 1px 6px;
  border-radius: 10px;
  background: #f1f5f9;
  color: #475569;
}

.domain-tab-btn.active .tab-count-pill {
  background: rgba(255, 255, 255, 0.25);
  color: #ffffff;
}

.interview-cards-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.interview-qa-card {
  padding: 16px 20px;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
}

.qa-header-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}

.qa-badges {
  display: flex;
  align-items: center;
  gap: 6px;
  flex-wrap: wrap;
}

.round-chip {
  font-size: 10px;
  font-weight: 800;
  text-transform: uppercase;
  padding: 2px 6px;
  border-radius: 4px;
  background: #f1f5f9;
  color: #334155;
}

.category-chip {
  font-size: 11px;
  font-weight: 600;
  padding: 2px 7px;
  border-radius: 4px;
  background: #ecfdf5;
  color: #065f46;
}

.difficulty-chip {
  font-size: 10px;
  font-weight: 800;
  text-transform: uppercase;
  padding: 2px 6px;
  border-radius: 10px;
}

.difficulty-chip.easy {
  background: #dcfce7;
  color: #15803d;
}

.difficulty-chip.medium {
  background: #fef3c7;
  color: #b45309;
}

.difficulty-chip.hard {
  background: #fee2e2;
  color: #b91c1c;
}

.qa-index {
  font-size: 12px;
  font-weight: 700;
  color: #94a3b8;
  font-family: monospace;
}

.qa-question-text {
  margin: 0 0 12px;
  font-size: 15px;
  font-weight: 700;
  color: #0f172a;
  line-height: 1.45;
}

.qa-expand-container {
  border-top: 1px solid #f1f5f9;
  padding-top: 10px;
}

.qa-accordion-toggle {
  display: flex;
  align-items: center;
  justify-content: space-between;
  width: 100%;
  padding: 8px 12px;
  border-radius: 6px;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  color: #0f172a;
  font-size: 12px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.15s ease;
}

.qa-accordion-toggle:hover {
  background: #f1f5f9;
}

.qa-accordion-toggle.active {
  background: #ecfdf5;
  border-color: #a7f3d0;
  color: #065f46;
}

.qa-answer-drawer {
  margin-top: 10px;
  padding: 14px;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
}

.drawer-header {
  font-size: 12px;
  color: #0f172a;
  margin-bottom: 6px;
}

.drawer-text {
  margin: 0;
  font-size: 13px;
  color: #334155;
  line-height: 1.6;
  white-space: pre-line;
}

/* Common States */
.loading-state, .empty-state, .access-notice {
  padding: 30px;
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 12px;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
}

.spinner {
  width: 24px;
  height: 24px;
  border: 3px solid #e2e8f0;
  border-top-color: #0f172a;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

/* Responsive adjustments */
@media (max-width: 900px) {
  .table-header-row,
  .problem-table-row {
    grid-template-columns: 36px 40px 1fr 100px 80px;
  }
  .col-pattern, .th-col.col-pattern {
    display: none;
  }
}

@media (max-width: 640px) {
  .table-header-row {
    display: none;
  }
  .problem-table-row {
    grid-template-columns: 32px 1fr auto;
    gap: 8px;
    padding: 12px;
  }
  .col-id, .th-col.col-id {
    display: none;
  }
  .col-difficulty {
    display: none;
  }
  .hub-header {
    flex-direction: column;
    align-items: flex-start;
  }
  .hub-metric-block {
    width: 100%;
    flex-direction: column;
    align-items: stretch;
  }
  .continue-action-btn {
    justify-content: center;
  }
}
</style>
