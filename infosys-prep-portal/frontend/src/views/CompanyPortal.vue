<template>
  <section class="portal-page">
    <RouterLink class="back-link" to="/">← All company portals</RouterLink>
    <p v-if="pageError" class="portal-notice error" role="alert">{{ pageError }}</p>
    <p v-else-if="loadingCompany" class="portal-notice" role="status">Loading portal…</p>

    <template v-else-if="company">
      <header class="portal-hero">
        <div class="portal-heading">
          <span class="company-mark" :class="{ 'has-logo': companyLogoUrl(company.slug) }" :style="{ backgroundColor: companyLogoUrl(company.slug) ? '#fff' : company.color }" aria-hidden="true">
            <img v-if="companyLogoUrl(company.slug)" class="company-logo" :src="companyLogoUrl(company.slug)" alt="" />
            <template v-else>{{ company.icon }}</template>
          </span>
          <div>
            <p class="eyebrow">COMPANY-STYLE PRACTICE</p>
            <h1>{{ company.name }} Preparation</h1>
          </div>
        </div>
        <p>{{ company.description }}</p>
        <p class="disclaimer">{{ company.disclaimer }} Patterns can change between hiring cycles and vary by role.</p>
        <p class="disclaimer">{{ company.question_scope }}</p>
        <div class="summary-stats">
          <div><strong>{{ company.total_problems }}</strong><span>available questions</span></div>
          <div><strong>{{ company.solved_problems }}</strong><span>solved</span></div>
          <div><strong>{{ company.progress_pct }}%</strong><span>question completion</span></div>
        </div>
        <div class="portal-progress"><span :style="{ width: `${company.progress_pct}%` }"></span></div>
      </header>

      <section class="track-section">
        <div class="portal-section-title">
          <div>
            <p class="eyebrow">PREPARATION TRACKS</p>
            <h2>Choose your level</h2>
          </div>
          <button type="button" class="secondary-button" disabled title="Mock assessments are not yet available">Mock assessments coming soon</button>
        </div>
        <div class="track-list">
          <button
            v-for="item in company.tracks"
            :key="item.track"
            type="button"
            :class="['track-option', { selected: filters.track === item.track }]"
            @click="selectTrack(item.track)"
          >
            <strong>{{ item.name }}</strong>
            <span>{{ item.level }} · {{ item.badge }}</span>
          </button>
        </div>
      </section>

      <section class="category-section">
        <div class="portal-section-title">
          <div>
            <p class="eyebrow">LEARNING CATEGORIES</p>
            <h2>Preparation topics</h2>
          </div>
        </div>
        <div class="category-list">
          <span v-for="category in company.categories" :key="category.slug" class="category-chip">
            <span aria-hidden="true">{{ category.icon }}</span> {{ category.name }}
          </span>
        </div>
      </section>

      <section class="problem-section">
        <div class="portal-section-title">
          <div>
            <p class="eyebrow">PRACTICE LIBRARY</p>
            <h2>Problems <span class="result-count">({{ result.total }})</span></h2>
          </div>
        </div>
        <form class="filters" @submit.prevent="applyFilters">
          <label>
            <span>Search</span>
            <input v-model="draftSearch" type="search" placeholder="Title, topic, pattern" />
          </label>
          <label>
            <span>Topic</span>
            <select v-model="draftTopic">
              <option value="">All topics</option>
              <option v-for="topic in company.topics" :key="topic" :value="topic">{{ topic }}</option>
            </select>
          </label>
          <label>
            <span>Assessment category</span>
            <select v-model="draftCategory">
              <option value="">All assigned categories</option>
              <option v-for="category in availableCategories" :key="category.slug" :value="category.slug">
                {{ category.name }}
              </option>
            </select>
          </label>
          <label>
            <span>Difficulty</span>
            <select v-model="draftDifficulty">
              <option value="">All difficulties</option>
              <option value="easy">Easy</option>
              <option value="medium">Medium</option>
              <option value="hard">Hard</option>
              <option value="advanced">Advanced</option>
            </select>
          </label>
          <label>
            <span>Status</span>
            <select v-model="draftStatus">
              <option value="all">All questions</option>
              <option value="attempted">Attempted</option>
              <option value="solved">Solved</option>
              <option value="unsolved">Unsolved</option>
            </select>
          </label>
          <button type="submit">Apply filters</button>
        </form>

        <p v-if="problemError" class="portal-notice error" role="alert">{{ problemError }}</p>
        <p v-else-if="loadingProblems" class="portal-notice" role="status">Loading questions…</p>
        <p v-else-if="result.problems.length === 0" class="portal-notice">No problems match the selected filters.</p>

        <div v-else class="problem-list">
          <article v-for="(problem, index) in result.problems" :key="problem.id" class="problem-row">
            <span class="problem-number">{{ result.offset + index + 1 }}</span>
            <div class="problem-content">
              <h3><RouterLink :to="`/problems/${problem.id}`">{{ problem.title }}</RouterLink></h3>
              <div class="problem-meta">
                <span>{{ problem.topic }}</span>
                <span class="difficulty" :class="`difficulty-${problem.difficulty}`">{{ formatDifficulty(problem.difficulty) }}</span>
                <span>{{ problem.level || 'Practice' }}</span>
                <span v-if="problem.attempts">{{ problem.attempts }} attempt{{ problem.attempts === 1 ? '' : 's' }}</span>
              </div>
            </div>
            <span v-if="problem.is_solved" class="solved-badge">Solved</span>
            <span v-else-if="problem.is_attempted" class="attempted-badge">Attempted</span>
            <RouterLink class="solve-button" :to="`/problems/${problem.id}`"><span>Solve problem</span><span class="solve-arrow" aria-hidden="true">→</span></RouterLink>
          </article>
        </div>

        <div v-if="result.total > result.limit" class="pagination">
          <button type="button" class="secondary-button" :disabled="result.offset === 0 || loadingProblems" @click="changePage(-1)">Previous</button>
          <span>{{ result.offset + 1 }}–{{ Math.min(result.offset + result.problems.length, result.total) }} of {{ result.total }}</span>
          <button type="button" class="secondary-button" :disabled="result.offset + result.limit >= result.total || loadingProblems" @click="changePage(1)">Next</button>
        </div>
      </section>
    </template>
  </section>
</template>

<script setup>
import { computed, onMounted, reactive, ref, watch } from 'vue'
import { RouterLink, useRoute } from 'vue-router'
import { companyLogoUrl, companyService } from '../services/companyService'

const route = useRoute()
const company = ref(null)
const loadingCompany = ref(true)
const loadingProblems = ref(false)
const pageError = ref('')
const problemError = ref('')
const draftSearch = ref('')
const draftTopic = ref('')
const draftCategory = ref('')
const draftDifficulty = ref('')
const draftStatus = ref('all')
const filters = reactive({ search: '', topic: '', category: '', difficulty: '', status: 'all', track: '', offset: 0 })
const result = ref({ total: 0, offset: 0, limit: 25, problems: [] })
const availableCategories = computed(() => (company.value?.categories || [])
  .filter((category) => company.value?.question_categories?.includes(category.slug)))

function formatDifficulty(value) {
  return ({ easy: 'Easy', medium: 'Medium', hard: 'Hard', advanced: 'Advanced' })[value] || value
}

async function loadCompany() {
  loadingCompany.value = true
  pageError.value = ''
  try {
    company.value = await companyService.get(String(route.params.slug))
    await loadProblems()
  } catch (error) {
    pageError.value = error.response?.data?.detail || 'Could not load this company portal.'
  } finally {
    loadingCompany.value = false
  }
}

async function loadProblems() {
  loadingProblems.value = true
  problemError.value = ''
  try {
    result.value = await companyService.listProblems(String(route.params.slug), {
      search: filters.search || undefined,
      topic: filters.topic || undefined,
      category: filters.category || undefined,
      difficulty: filters.difficulty || undefined,
      status: filters.status,
      track: filters.track || undefined,
      offset: filters.offset,
      limit: 25,
    })
  } catch (error) {
    problemError.value = error.response?.data?.detail || 'Could not load questions.'
  } finally {
    loadingProblems.value = false
  }
}

function applyFilters() {
  filters.search = draftSearch.value.trim()
  filters.topic = draftTopic.value
  filters.category = draftCategory.value
  filters.difficulty = draftDifficulty.value
  filters.status = draftStatus.value
  filters.offset = 0
  loadProblems()
}

function selectTrack(track) {
  filters.track = filters.track === track ? '' : track
  filters.offset = 0
  loadProblems()
}

function changePage(direction) {
  filters.offset = Math.max(0, filters.offset + direction * result.value.limit)
  loadProblems()
}

onMounted(loadCompany)
watch(() => route.params.slug, () => {
  filters.search = ''
  filters.topic = ''
  filters.category = ''
  filters.difficulty = ''
  filters.status = 'all'
  filters.track = ''
  filters.offset = 0
  draftSearch.value = ''
  draftTopic.value = ''
  draftCategory.value = ''
  draftDifficulty.value = ''
  draftStatus.value = 'all'
  loadCompany()
})
</script>

<style scoped>
.portal-page {
  display: grid;
  gap: 28px;
}
.back-link {
  color: #175b45;
  font-size: 13px;
  font-weight: 700;
}
.portal-hero {
  padding: clamp(22px, 4vw, 36px);
  border: 1px solid #dce4df;
  border-radius: 16px;
  background: linear-gradient(135deg, #fff, #f3f8f5);
}
.portal-heading {
  display: flex;
  align-items: center;
  gap: 16px;
}
.company-mark {
  width: 58px;
  height: 58px;
  display: grid;
  place-items: center;
  flex: 0 0 auto;
  border-radius: 16px;
  font-size: 30px;
}
.company-mark.has-logo {
  border: 1px solid #dce4df;
}
.company-logo {
  display: block;
  width: 72%;
  height: 72%;
  object-fit: contain;
}
.eyebrow {
  margin: 0 0 5px;
}
h1,
h2,
h3,
p {
  margin-top: 0;
}
h1 {
  margin-bottom: 0;
  color: #183e33;
  font-size: clamp(25px, 4vw, 34px);
}
.portal-hero > p {
  max-width: 760px;
  margin: 18px 0 0;
  color: #475569;
  line-height: 1.6;
}
.portal-hero .disclaimer {
  margin-top: 8px;
  font-size: 12px;
}
.summary-stats {
  display: flex;
  flex-wrap: wrap;
  gap: 30px;
  margin: 24px 0 12px;
}
.summary-stats div {
  display: grid;
  gap: 3px;
}
.summary-stats strong {
  color: #183e33;
  font-size: 21px;
}
.summary-stats span,
.result-count {
  color: #64748b;
  font-size: 12px;
}
.portal-progress {
  height: 8px;
  overflow: hidden;
  border-radius: 99px;
  background: #dce4df;
}
.portal-progress span {
  display: block;
  height: 100%;
  background: #16835d;
}
.portal-section-title {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  margin-bottom: 12px;
}
.portal-section-title h2 {
  margin: 0;
  color: #183e33;
  font-size: 21px;
}
.track-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
  gap: 10px;
}
.track-option {
  display: grid;
  justify-items: start;
  gap: 5px;
  padding: 14px;
  border: 1px solid #dce4df;
  border-radius: 10px;
  background: #fff;
  color: #183e33;
  text-align: left;
}
.track-option span {
  color: #64748b;
  font-size: 11px;
  font-weight: 500;
}
.track-option.selected {
  border-color: #16835d;
  box-shadow: inset 0 0 0 1px #16835d;
}
.category-list {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}
.category-chip {
  padding: 8px 10px;
  border: 1px solid #dce4df;
  border-radius: 999px;
  background: #fff;
  color: #475569;
  font-size: 12px;
}
.filters {
  display: grid;
  grid-template-columns: minmax(180px, 1.5fr) repeat(3, minmax(130px, 1fr)) auto;
  align-items: end;
  gap: 10px;
  margin-bottom: 14px;
}
.filters label {
  display: grid;
  gap: 5px;
  color: #475569;
  font-size: 11px;
  font-weight: 700;
}
.filters input,
.filters select {
  width: 100%;
  height: 38px;
  min-width: 0;
  padding: 0 9px;
  border: 1px solid #cbd5e1;
  border-radius: 7px;
  background: #fff;
  color: #0f172a;
  font: inherit;
}
.filters button,
.solve-button {
  min-height: 38px;
  padding: 0 12px;
  border-radius: 7px;
  background: #175b45;
  color: #fff;
  font-size: 12px;
  font-weight: 700;
  white-space: nowrap;
}
.problem-list {
  overflow: hidden;
  border: 1px solid #dce4df;
  border-radius: 12px;
  background: #fff;
}
.problem-row {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 15px;
  border-bottom: 1px solid #edf1ee;
}
.problem-row:last-child {
  border-bottom: 0;
}
.problem-number {
  width: 26px;
  color: #94a3b8;
  font-size: 12px;
  text-align: center;
}
.problem-content {
  flex: 1;
  min-width: 0;
}
.problem-content h3 {
  margin: 0 0 6px;
  font-size: 14px;
}
.problem-content h3 a {
  color: #183e33;
}
.problem-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  color: #64748b;
  font-size: 11px;
}
.difficulty,
.solved-badge,
.attempted-badge {
  padding: 3px 7px;
  border-radius: 999px;
  background: #f1f5f9;
}
.difficulty-easy {
  color: #16704f;
  background: #e8f6ef;
}
.difficulty-medium {
  color: #9a5a00;
  background: #fff5db;
}
.difficulty-hard {
  color: #b42318;
  background: #fff0ed;
}
.difficulty-advanced {
  color: #5b21b6;
  background: #ede9fe;
}
.solved-badge,
.attempted-badge {
  color: #16704f;
  font-size: 10px;
  white-space: nowrap;
}
.attempted-badge {
  color: #9a5a00;
}
.portal-notice {
  margin: 0;
  padding: 14px;
  border-radius: 9px;
  background: #fff;
  color: #475569;
}
.portal-notice.error {
  color: #b42318;
}
.secondary-button {
  padding: 8px 10px;
  border: 1px solid #cbd5e1;
  border-radius: 7px;
  background: #fff;
  color: #475569;
  font-size: 11px;
}
.secondary-button:disabled {
  cursor: not-allowed;
  opacity: 0.65;
}
.pagination {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 14px;
  margin-top: 14px;
  color: #64748b;
  font-size: 12px;
}
@media (max-width: 780px) {
  .filters {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
@media (max-width: 540px) {
  .filters {
    grid-template-columns: 1fr;
  }
  .problem-row {
    align-items: flex-start;
    flex-wrap: wrap;
  }
  .solve-button {
    margin-left: 40px;
  }
}
</style>
