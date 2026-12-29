<template>
  <section class="company-section">
    <div class="section-heading">
      <div>
        <p class="eyebrow">TARGETED PREPARATION</p>
        <div class="section-title-row">
          <h2>Company practice portals</h2>
          <span v-if="!loading && !error" class="portal-count">{{ filteredCompanies.length }} available</span>
        </div>
        <p class="section-intro">Explore company-style practice tracks. Question patterns may change between hiring cycles.</p>
        <p v-if="companies.length" class="scope-note">{{ companies[0].question_scope }}</p>
      </div>
    </div>

    <div class="company-controls">
      <label class="control-field">
        <span>Search portals</span>
        <input v-model="search" type="search" placeholder="Search company or category" />
      </label>
      <label class="control-field">
        <span>Category</span>
        <select v-model="category">
          <option value="">All categories</option>
          <option v-for="item in categories" :key="item" :value="item">{{ item }}</option>
        </select>
      </label>
      <label class="control-field">
        <span>Sort by</span>
        <select v-model="sort">
          <option value="name">Company name</option>
          <option value="progress">Progress</option>
          <option value="questions">Question count</option>
        </select>
      </label>
    </div>

    <p v-if="error" class="company-message error-message" role="alert">{{ error }}</p>
    <p v-else-if="loading" class="company-message" role="status">Loading company portals…</p>
    <p v-else-if="filteredCompanies.length === 0" class="company-message">No portals match those filters.</p>

    <div v-else class="company-grid">
      <RouterLink
        v-for="company in filteredCompanies"
        :key="company.slug"
        :to="`/companies/${company.slug}`"
        class="company-card"
        :style="{ '--company-accent': company.color }"
      >
        <div class="card-top">
          <span class="company-mark" :class="{ 'has-logo': companyLogoUrl(company.slug) }" :style="{ backgroundColor: companyLogoUrl(company.slug) ? '#fff' : company.color }" aria-hidden="true">
            <img v-if="companyLogoUrl(company.slug)" class="company-logo" :src="companyLogoUrl(company.slug)" alt="" loading="lazy" />
            <template v-else>{{ company.icon }}</template>
          </span>
          <span class="company-count">{{ company.total_problems }} practice questions</span>
        </div>
        <h3>{{ company.name }}</h3>
        <p class="company-description">{{ company.description }}</p>
        <div class="category-list" aria-label="Preparation categories">
          <span v-for="item in company.categories.slice(0, 3)" :key="item.slug" class="category-chip">{{ item.name }}</span>
          <span v-if="company.categories.length > 3" class="category-chip more-chip">+{{ company.categories.length - 3 }}</span>
        </div>
        <div class="progress-label">
          <span>{{ company.solved_problems }} solved</span>
          <span>{{ company.progress_pct }}%</span>
        </div>
        <div
          class="progress-track"
          role="progressbar"
          :aria-label="`${company.name} question completion`"
          :aria-valuenow="company.progress_pct"
          aria-valuemin="0"
          aria-valuemax="100"
        >
          <span :style="{ width: `${company.progress_pct}%` }"></span>
        </div>
        <div class="difficulty-row" aria-label="Question counts by difficulty">
          <span>Easy {{ company.difficulty_counts?.easy ?? 0 }}</span>
          <span>Medium {{ company.difficulty_counts?.medium ?? 0 }}</span>
          <span>Hard {{ company.difficulty_counts?.hard ?? 0 }}</span>
          <span>Advanced {{ company.difficulty_counts?.advanced ?? 0 }}</span>
        </div>
        <span class="company-link">{{ company.solved_problems ? 'Continue Practice' : 'Start Practice' }} <span aria-hidden="true">→</span></span>
      </RouterLink>
    </div>
  </section>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { RouterLink } from 'vue-router'
import { companyLogoUrl, companyService } from '../services/companyService'

const companies = ref([])
const loading = ref(true)
const error = ref('')
const search = ref('')
const category = ref('')
const sort = ref('name')

const categories = computed(() => [...new Set(
  companies.value.flatMap((company) => company.categories.map((item) => item.name)),
)].sort((a, b) => a.localeCompare(b)))

const filteredCompanies = computed(() => {
  const term = search.value.trim().toLowerCase()
  return companies.value
    .filter((company) => !category.value || company.categories.some((item) => item.name === category.value))
    .filter((company) => !term || [
      company.name,
      company.description,
      ...company.categories.map((item) => item.name),
    ].some((value) => value.toLowerCase().includes(term)))
    .sort((a, b) => {
      if (sort.value === 'progress') return b.progress_pct - a.progress_pct || a.name.localeCompare(b.name)
      if (sort.value === 'questions') return b.total_problems - a.total_problems || a.name.localeCompare(b.name)
      return a.name.localeCompare(b.name)
    })
})

onMounted(async () => {
  try {
    companies.value = await companyService.list()
  } catch (requestError) {
    error.value = requestError.response?.data?.detail || 'Could not load company portals.'
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.company-section {
  display: grid;
  gap: 20px;
}
.section-title-row {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}
.section-title-row h2 {
  margin: 4px 0 0;
  color: #0f172a;
  font-size: clamp(22px, 3vw, 28px);
  font-weight: 750;
  letter-spacing: -0.8px;
}
.portal-count {
  margin-top: 4px;
  padding: 5px 9px;
  border: 1px solid #dbeafe;
  border-radius: 999px;
  background: #eff6ff;
  color: #1d4ed8;
  font-size: 10px;
  font-weight: 800;
}
.section-intro {
  margin: 8px 0 0;
  color: #64748b;
  font-size: 13px;
  line-height: 1.6;
}
.scope-note {
  margin: 8px 0 0;
  color: #8793a7;
  font-size: 10px;
  line-height: 1.5;
}
.company-controls {
  display: grid;
  grid-template-columns: minmax(200px, 1fr) repeat(2, minmax(160px, 220px));
  gap: 10px;
  padding: 12px;
  border: 1px solid #e6ebf2;
  border-radius: 14px;
  background: #fff;
  box-shadow: 0 4px 16px rgba(15, 23, 42, 0.035);
}
.control-field {
  display: grid;
  gap: 5px;
  color: #475569;
  font-size: 10px;
  font-weight: 700;
}
.control-field input,
.control-field select {
  min-width: 0;
  height: 39px;
  border: 1px solid #dbe2ec;
  border-radius: 9px;
  padding: 0 10px;
  background: #fbfcfe;
  color: #0f172a;
  font: inherit;
  outline: none;
  transition: border-color 0.16s ease, box-shadow 0.16s ease, background 0.16s ease;
}
.control-field input:focus,
.control-field select:focus {
  border-color: #60a5fa;
  background: #fff;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.12);
}
.company-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 265px), 1fr));
  gap: 14px;
}
.company-card {
  position: relative;
  min-width: 0;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  padding: 19px;
  border: 1px solid #e1e7f0;
  border-radius: 16px;
  background:
    radial-gradient(ellipse at 100% 0, color-mix(in srgb, var(--company-accent) 7%, transparent), transparent 40%),
    #fff;
  color: inherit;
  box-shadow: 0 5px 18px rgba(15, 23, 42, 0.035);
  transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
}
.company-card::before {
  position: absolute;
  inset: 0 auto 0 0;
  width: 3px;
  background: var(--company-accent);
  content: "";
  opacity: 0.75;
}
.company-card:hover {
  transform: translateY(-3px);
  border-color: color-mix(in srgb, var(--company-accent) 45%, #dbe2ec);
  box-shadow: 0 14px 28px rgba(15, 23, 42, 0.09);
}
.card-top,
.progress-label,
.difficulty-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}
.company-mark {
  width: 42px;
  height: 42px;
  display: grid;
  place-items: center;
  border-radius: 13px;
  box-shadow: 0 5px 12px rgba(15, 23, 42, 0.1);
  font-size: 22px;
}
.company-mark.has-logo {
  border: 1px solid #e5eaf2;
}
.company-logo {
  display: block;
  width: 72%;
  height: 72%;
  object-fit: contain;
}
.company-count {
  padding: 6px 8px;
  border: 1px solid #e5eaf2;
  border-radius: 999px;
  background: rgba(255,255,255,0.82);
  color: #536176;
  font-size: 9px;
  font-weight: 700;
}
.company-card h3 {
  margin: 15px 0 5px;
  color: #101b31;
  font-size: 17px;
  font-weight: 750;
  letter-spacing: -0.25px;
}
.company-description {
  min-height: 58px;
  margin: 0 0 12px;
  color: #64748b;
  font-size: 11px;
  line-height: 1.6;
}
.category-list {
  min-height: 28px;
  display: flex;
  flex-wrap: wrap;
  gap: 5px;
  margin-bottom: 15px;
}
.category-chip {
  padding: 5px 8px;
  border-radius: 999px;
  background: #f2f5f9;
  color: #516075;
  font-size: 9px;
  font-weight: 600;
}
.more-chip {
  font-weight: 700;
}
.progress-label {
  margin-bottom: 7px;
  color: #576579;
  font-size: 10px;
  font-weight: 600;
}
.progress-track {
  height: 5px;
  overflow: hidden;
  border-radius: 99px;
  background: #e2e8f0;
}
.progress-track span {
  display: block;
  height: 100%;
  border-radius: inherit;
  background: linear-gradient(90deg, #18a6c9, #5269e8);
}
.difficulty-row {
  margin-top: 12px;
  color: #657187;
  font-size: 9px;
  font-weight: 600;
}
.company-link {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-top: 16px;
  padding-top: 12px;
  border-top: 1px solid #edf0f5;
  color: #1d4ed8;
  font-size: 11px;
  font-weight: 800;
}
.company-link span {
  font-size: 15px;
  transition: transform 0.18s ease;
}
.company-card:hover .company-link span {
  transform: translateX(3px);
}
.company-message {
  margin: 0;
  padding: 18px;
  border-radius: 10px;
  background: #fff;
  color: #475569;
}
.error-message {
  color: #b42318;
}
@media (max-width: 640px) {
  .company-controls {
    grid-template-columns: 1fr;
  }
}
</style>
