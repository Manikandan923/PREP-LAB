<template>
  <article class="resume-paper" :class="`template-${resume.template_name}`">
    <header class="resume-header">
      <h1>{{ content.full_name || 'Your Name' }}</h1>
      <p v-if="contactItems.length" class="contact-line">
        <template v-for="(item, index) in contactItems" :key="item.label">
          <span v-if="index"> · </span>
          <a v-if="item.href" :href="item.href" target="_blank" rel="noopener noreferrer">{{ item.label }}</a>
          <span v-else>{{ item.label }}</span>
        </template>
      </p>
    </header>

    <section v-for="section in visibleSections" :key="section" class="resume-section">
      <h2>{{ labels[section] }}</h2>
      <p v-if="section === 'summary' && content.summary" class="summary">{{ content.summary }}</p>
      <div v-else-if="section === 'skills'" class="skills-list">
        <p v-for="category in skillCategories" :key="category.key" v-show="content.skills?.[category.key]?.length"><strong>{{ category.label }}:</strong> {{ (content.skills?.[category.key] || []).join(', ') }}</p>
      </div>
      <div v-else-if="section === 'education'" class="items">
        <article v-for="(item, index) in content.education || []" :key="index" class="resume-item" v-show="hasValues(item)">
          <h3>{{ joined(item.degree, item.specialization, item.institution) }}</h3>
          <p>{{ joined(item.graduation_year, item.grade) }}</p>
        </article>
      </div>
      <div v-else-if="section === 'projects'" class="items">
        <article v-for="(item, index) in content.projects || []" :key="index" class="resume-item" v-show="hasValues(item)">
          <h3>{{ item.title || 'Project' }}</h3><p v-if="item.description">{{ item.description }}</p>
          <p v-if="item.technologies?.length"><strong>Technologies:</strong> {{ item.technologies.join(', ') }}</p>
          <ul><li v-for="(line, lineIndex) in [...(item.responsibilities || []), ...(item.outcomes || [])]" :key="lineIndex">{{ line }}</li></ul>
          <p class="preview-links"><a v-if="safeUrl(item.github_url)" :href="safeUrl(item.github_url)" target="_blank" rel="noopener noreferrer">GitHub repository</a><a v-if="safeUrl(item.demo_url)" :href="safeUrl(item.demo_url)" target="_blank" rel="noopener noreferrer">Live demo</a></p>
        </article>
      </div>
      <div v-else-if="section === 'experience'" class="items">
        <article v-for="(item, index) in content.experience || []" :key="index" class="resume-item" v-show="hasValues(item)">
          <h3>{{ joined(item.role, item.organization) }}</h3><p>{{ joined(item.start_date, item.current ? 'Present' : item.end_date) }}</p>
          <ul><li v-for="(line, lineIndex) in [...(item.responsibilities || []), ...(item.accomplishments || [])]" :key="lineIndex">{{ line }}</li></ul>
        </article>
      </div>
      <div v-else-if="section === 'certifications'" class="items">
        <article v-for="(item, index) in content.certifications || []" :key="index" class="resume-item" v-show="hasValues(item)">
          <h3>{{ item.name }}</h3><p>{{ joined(item.issuer, item.issue_date) }} <a v-if="safeUrl(item.credential_url)" :href="safeUrl(item.credential_url)" target="_blank" rel="noopener noreferrer">Credential</a></p>
          <ul><li v-for="(line, lineIndex) in item.achievements || []" :key="lineIndex">{{ line }}</li></ul>
        </article>
      </div>
      <ul v-else-if="section === 'achievements'" class="achievement-list"><li v-for="(item, index) in content.achievements || []" :key="index">{{ item }}</li></ul>
      <p v-if="!hasSectionContent(section)" class="empty-section">No details added</p>
    </section>
    <p v-if="!visibleSections.length" class="empty-section">Choose sections to include in your resume.</p>
  </article>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({ resume: { type: Object, required: true } })
const labels = { summary: 'Professional Summary', skills: 'Technical Skills', projects: 'Projects', experience: 'Experience', education: 'Education', certifications: 'Certifications', achievements: 'Achievements' }
const skillCategories = [
  { key: 'programming_languages', label: 'Programming languages' },
  { key: 'frameworks_libraries', label: 'Frameworks & libraries' },
  { key: 'databases', label: 'Databases' },
  { key: 'developer_tools', label: 'Developer tools' },
  { key: 'other', label: 'Other skills' },
]
const content = computed(() => props.resume.resume_content || {})
const visibleSections = computed(() => (props.resume.section_order || []).filter((section) => (content.value.included_sections || []).includes(section)))
const contactItems = computed(() => {
  const data = content.value
  return [
    { label: data.email || '', href: data.email ? `mailto:${data.email}` : '' },
    { label: data.phone || '' },
    { label: data.location || '' },
    { label: 'LinkedIn', href: safeUrl(data.linkedin_url) },
    { label: 'GitHub', href: safeUrl(data.github_url) },
    { label: 'Portfolio', href: safeUrl(data.portfolio_url) },
  ].filter((item) => item.label)
})
function safeUrl(value) {
  if (!value) return ''
  try {
    const url = new URL(value)
    return ['http:', 'https:'].includes(url.protocol) ? url.href : ''
  } catch {
    return ''
  }
}
function joined(...values) { return values.map((value) => String(value || '').trim()).filter(Boolean).join(' · ') }
function hasValues(item) { return Object.values(item || {}).some((value) => Array.isArray(value) ? value.length > 0 : Boolean(String(value || '').trim())) }
function hasSectionContent(section) {
  const data = content.value
  if (section === 'summary') return Boolean(data.summary)
  if (section === 'skills') return Object.values(data.skills || {}).some((items) => items?.length)
  if (section === 'education') return (data.education || []).some(hasValues)
  if (section === 'projects') return (data.projects || []).some(hasValues)
  if (section === 'experience') return (data.experience || []).some(hasValues)
  if (section === 'certifications') return (data.certifications || []).some(hasValues)
  if (section === 'achievements') return (data.achievements || []).length > 0
  return false
}
</script>

<style scoped>
.resume-paper{min-height:420px;padding:30px 26px;background:#fff;color:#27342f;border:1px solid #d9e1dc;box-shadow:0 3px 14px #233a2d12;font-family:Arial,Helvetica,sans-serif;font-size:10px;line-height:1.45}.resume-header{padding-bottom:13px;border-bottom:1px solid #aebbb3}.resume-header h1{margin:0 0 5px;font-size:22px;line-height:1.2}.contact-line{margin:0;color:#4d5b54;overflow-wrap:anywhere}.contact-line a,.resume-item a{color:#17634a;text-decoration:underline}.resume-section{margin-top:13px;break-inside:avoid}.resume-section h2{margin:0 0 5px;padding-bottom:3px;border-bottom:1px solid #aebbb3;font-size:11px;text-transform:uppercase}.resume-section p{margin:2px 0}.resume-item{margin:0 0 8px;break-inside:avoid}.resume-item h3{margin:0;font-size:10px}.resume-item ul,.achievement-list{margin:3px 0;padding-left:16px}.skills-list p{margin:2px 0}.summary{white-space:pre-line}.empty-section{color:#8b9890;font-style:italic}.preview-links{display:flex;gap:12px}.template-modern{border-top:5px solid #18745a}.template-modern .resume-header h1{color:#145c4b}.template-developer{border-top:5px solid #286284}.template-developer .resume-section h2{color:#1e5675}@media(max-width:920px){.resume-paper{padding:22px 18px}}@media print{.resume-paper{box-shadow:none;border:0}}
</style>
