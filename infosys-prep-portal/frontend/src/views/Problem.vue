<template>
  <div v-if="problem" class="ide-container">
    <!-- Top Header Bar -->
    <header class="ide-header card">
      <div class="header-left">
        <router-link to="/problems" class="back-nav" title="Back to Practice Hub">
          <span class="back-arrow">&larr;</span>
          <span class="back-text">Problems</span>
        </router-link>
        <span class="nav-divider">/</span>
        <h1 class="problem-title">
          <span class="problem-num">#{{ problem.id }}</span>
          {{ problem.title }}
        </h1>
        <div class="header-tags">
          <span v-if="problem.pattern" class="tag-pill pattern-pill">{{ problem.pattern }}</span>
          <span class="tag-pill topic-pill">{{ problem.topic }}</span>
          <span class="tag-pill difficulty-pill" :class="problem.difficulty">{{ problem.difficulty }}</span>
          <span v-if="problem.is_solved" class="tag-pill solved-pill">✓ Solved</span>
        </div>
      </div>

      <div class="header-right">
        <div class="runtime-limits">
          <span class="limit-chip" title="Time Limit">⏱ {{ problem.time_limit_ms }} ms</span>
          <span class="limit-chip" title="Memory Limit">💾 {{ problem.memory_limit_mb }} MB</span>
        </div>
      </div>
    </header>

    <!-- Split IDE Workbench -->
    <div class="ide-workbench">
      <!-- LEFT PANE: Problem Description & Materials -->
      <section class="left-pane card">
        <nav class="pane-nav" role="tablist">
          <button
            class="pane-tab"
            :class="{ active: activeTab === 'description' }"
            role="tab"
            @click="activeTab = 'description'"
          >
            <span>📄</span> Description
          </button>
          <button
            class="pane-tab"
            :class="{ active: activeTab === 'hints' }"
            role="tab"
            @click="activeTab = 'hints'"
          >
            <span>💡</span> Hints
            <span class="tab-badge">{{ hints.length }} / {{ problem.hint_count }}</span>
          </button>
          <button
            class="pane-tab"
            :class="{ active: activeTab === 'examples' }"
            role="tab"
            @click="activeTab = 'examples'"
          >
            <span>🧪</span> Test Cases
            <span class="tab-badge">{{ problem.visible_test_cases.length }}</span>
          </button>
          <button
            v-if="hasAnalysisContent"
            class="pane-tab"
            :class="{ active: activeTab === 'analysis' }"
            role="tab"
            @click="activeTab = 'analysis'"
          >
            <span>🧠</span> Analysis
          </button>
        </nav>

        <div class="pane-scrollable">
          <!-- TAB 1: Description -->
          <div v-show="activeTab === 'description'" class="tab-content">
            <div class="statement-body">
              <p class="statement-paragraph">{{ problem.statement }}</p>
            </div>

            <div v-if="problem.input_format" class="content-block">
              <div class="block-label">
                <span class="label-dot"></span>
                <h4>Input Format</h4>
              </div>
              <pre class="code-preview">{{ problem.input_format }}</pre>
            </div>

            <div v-if="problem.output_format" class="content-block">
              <div class="block-label">
                <span class="label-dot"></span>
                <h4>Output Format</h4>
              </div>
              <pre class="code-preview">{{ problem.output_format }}</pre>
            </div>

            <div v-if="problem.constraints_text" class="content-block">
              <div class="block-label">
                <span class="label-dot"></span>
                <h4>Constraints</h4>
              </div>
              <pre class="code-preview constraints-preview">{{ problem.constraints_text }}</pre>
            </div>

            <div v-if="problem.visible_test_cases.length" class="content-block">
              <div class="block-label">
                <span class="label-dot"></span>
                <h4>Sample Test Cases</h4>
              </div>
              <div
                v-for="(test, index) in problem.visible_test_cases"
                :key="index"
                class="test-case-card"
              >
                <div class="case-header">
                  <strong>Example {{ index + 1 }}</strong>
                  <button
                    type="button"
                    class="copy-btn"
                    @click="copyTestCase(test.input, test.expected_output, index)"
                  >
                    {{ copiedIndex === index ? 'Copied ✓' : 'Copy' }}
                  </button>
                </div>
                <div class="case-grid">
                  <div>
                    <span class="case-sublabel">Input</span>
                    <pre class="case-pre">{{ test.input || '(empty)' }}</pre>
                  </div>
                  <div>
                    <span class="case-sublabel">Expected Output</span>
                    <pre class="case-pre">{{ test.expected_output || '(empty)' }}</pre>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- TAB 2: Progressive Hints -->
          <div v-show="activeTab === 'hints'" class="tab-content">
            <div class="tab-intro">
              <h3>Progressive Hints</h3>
              <p>Hints offer progressive clues without giving away the full code.</p>
            </div>

            <div v-if="hints.length" class="hints-flow">
              <article v-for="hint in hints" :key="hint.level" class="hint-card">
                <div class="hint-card-head">
                  <span class="hint-tag">Hint {{ hint.level }}</span>
                </div>
                <p class="hint-text">{{ hint.text }}</p>
              </article>
            </div>
            <p v-else class="empty-tab-note">No hints unlocked yet. Press the button below if you get stuck.</p>

            <button
              v-if="hints.length < problem.hint_count"
              type="button"
              class="primary-btn unlock-btn"
              :disabled="hintBusy"
              @click="getHint"
            >
              {{ hintBusy ? 'Unlocking Hint…' : hints.length ? 'Unlock Next Hint →' : 'Reveal First Hint 💡' }}
            </button>
            <p v-if="hintError" class="error-text" role="alert">{{ hintError }}</p>
          </div>

          <!-- TAB 3: Public Test Cases -->
          <div v-show="activeTab === 'examples'" class="tab-content">
            <div class="tab-intro">
              <h3>Public Test Cases</h3>
              <p>These test cases run every time you click <strong>Run Code</strong>.</p>
            </div>

            <div
              v-for="(test, index) in problem.visible_test_cases"
              :key="index"
              class="test-case-card"
            >
              <div class="case-header">
                <strong>Test Case {{ index + 1 }}</strong>
                <button
                  type="button"
                  class="copy-btn"
                  @click="copyTestCase(test.input, test.expected_output, index)"
                >
                  {{ copiedIndex === index ? 'Copied ✓' : 'Copy' }}
                </button>
              </div>
              <div class="case-grid">
                <div>
                  <span class="case-sublabel">Input</span>
                  <pre class="case-pre">{{ test.input || '(empty)' }}</pre>
                </div>
                <div>
                  <span class="case-sublabel">Expected Output</span>
                  <pre class="case-pre">{{ test.expected_output || '(empty)' }}</pre>
                </div>
              </div>
            </div>
          </div>

          <!-- TAB 4: Analysis & Concepts -->
          <div v-show="activeTab === 'analysis'" class="tab-content">
            <div v-if="problem.core_concept" class="analysis-box">
              <h4>🎯 Core Concept</h4>
              <p>{{ problem.core_concept }}</p>
            </div>

            <div v-if="problem.expected_approach" class="analysis-box">
              <h4>⚡ Recommended Approach</h4>
              <p>{{ problem.expected_approach }}</p>
            </div>

            <div v-if="problem.time_complexity || problem.space_complexity" class="complexity-container">
              <div v-if="problem.time_complexity" class="complexity-item">
                <span class="comp-label">Time Complexity</span>
                <strong>{{ problem.time_complexity }}</strong>
              </div>
              <div v-if="problem.space_complexity" class="complexity-item">
                <span class="comp-label">Space Complexity</span>
                <strong>{{ problem.space_complexity }}</strong>
              </div>
            </div>

            <div v-if="problem.common_mistake" class="analysis-box warning-box">
              <h4>⚠️ Common Pitfalls</h4>
              <p>{{ problem.common_mistake }}</p>
            </div>

            <div v-if="problem.edge_cases" class="analysis-box info-box">
              <h4>🔍 Critical Edge Cases</h4>
              <p>{{ problem.edge_cases }}</p>
            </div>
          </div>
        </div>
      </section>

      <!-- RIGHT PANE: Code Editor & Execution Deck -->
      <section class="right-pane">
        <!-- Editor Top Toolbar -->
        <div class="editor-bar">
          <div class="lang-picker-group">
            <span class="lang-symbol">{{ getLanguageSymbol(language) }}</span>
            <select
              id="language-select"
              v-model="language"
              :disabled="busy"
              aria-label="Language selection"
              @change="handleLanguageChange"
            >
              <option value="python">Python 3</option>
              <option value="javascript">JavaScript (Node)</option>
              <option value="java">Java 17</option>
              <option value="c">C (GCC)</option>
              <option value="cpp">C++ (GCC)</option>
            </select>
          </div>

          <div class="editor-shortcuts">
            <button
              type="button"
              class="toolbar-btn"
              title="Reset code to original starter template"
              :disabled="busy"
              @click="resetStarterCode"
            >
              ↺ Reset
            </button>
            <span class="hotkey-pill" title="Press Ctrl+Enter to run code">Ctrl + Enter</span>
          </div>
        </div>

        <!-- Editor Work Area with Synchronized Line Numbers -->
        <div class="editor-workspace">
          <div ref="gutterRef" class="line-gutter" aria-hidden="true">
            <div v-for="line in lineCount" :key="line" class="gutter-num">{{ line }}</div>
          </div>
          <textarea
            ref="textareaRef"
            id="code-editor"
            v-model="code"
            spellcheck="false"
            :disabled="busy"
            aria-label="Code Editor"
            placeholder="Write your solution here…"
            @scroll="syncScroll"
            @keydown="handleKeydown"
          ></textarea>
        </div>

        <!-- Action Control Bar (Pinned Below Editor) -->
        <div class="editor-control-bar">
          <div class="status-zone">
            <span v-if="busy" class="busy-pill">
              <span class="spinner"></span> {{ action === 'run' ? 'Running test cases…' : 'Executing submission…' }}
            </span>
            <span v-else-if="runResult" class="verdict-pill" :class="runResult.status">
              {{ runResult.status === 'accepted' ? '✓ Tests Passed' : runResult.status.replace('_', ' ') }}
            </span>
            <span v-else-if="submitResult" class="verdict-pill" :class="submitResult.status">
              {{ submitResult.status === 'accepted' ? '✓ Solved' : submitResult.status.replace('_', ' ') }}
            </span>
            <span v-else class="idle-label">Ready</span>
          </div>

          <div class="btn-cluster">
            <button
              type="button"
              class="exec-btn run-code-btn"
              :disabled="busy || !code.trim()"
              @click="runCode"
            >
              <span>▶</span> Run Code
            </button>
            <button
              type="button"
              class="exec-btn submit-code-btn"
              :disabled="busy || !code.trim()"
              @click="submitCode"
            >
              <span>✓</span> Submit
            </button>
          </div>
        </div>

        <!-- Execution Verdict & Output Drawer -->
        <div v-if="runResult || submitResult || requestError" class="console-drawer">
          <!-- Run Result Deck -->
          <div v-if="runResult" class="deck-card" :class="runResult.status">
            <div class="deck-header">
              <div class="deck-title-group">
                <span class="deck-badge" :class="runResult.status">
                  {{ runResult.status === 'accepted' ? 'Accepted' : runResult.status.replace('_', ' ').toUpperCase() }}
                </span>
                <span v-if="runResult.status !== 'system_error'" class="deck-metrics">
                  {{ runResult.passed_visible }} / {{ runResult.total_visible }} visible tests passed
                </span>
              </div>
              <span v-if="runResult.execution_ms != null" class="deck-time">⏱ {{ runResult.execution_ms }} ms</span>
              <span v-if="runResult.memory_kb != null" class="deck-time">💾 {{ runResult.memory_kb }} KB</span>
            </div>
            <pre class="deck-message">{{ runResult.message }}</pre>
          </div>

          <!-- Submit Result Deck -->
          <div v-if="submitResult" class="deck-card" :class="submitResult.status">
            <div class="deck-header">
              <div class="deck-title-group">
                <span class="deck-badge" :class="submitResult.status">
                  {{ submitResult.status === 'accepted' ? 'Accepted' : submitResult.status.replace('_', ' ').toUpperCase() }}
                </span>
                <span class="deck-metrics">
                  {{ submitResult.passed_hidden }} / {{ submitResult.total_hidden }} hidden tests passed
                </span>
              </div>
            </div>
            <pre class="deck-message">{{ submitResult.message }}</pre>
            <p v-if="submitResult.execution_ms != null || submitResult.memory_kb != null" class="deck-category">
              Max per-case:
              <span v-if="submitResult.execution_ms != null">{{ submitResult.execution_ms }} ms</span>
              <span v-if="submitResult.memory_kb != null">{{ submitResult.memory_kb }} KB</span>
            </p>
            <p v-if="submitResult.failure_category" class="deck-category">
              Failure Category: <strong>{{ submitResult.failure_category }}</strong>
            </p>
          </div>

          <!-- Error Alert -->
          <p v-if="requestError" class="deck-error" role="alert">{{ requestError }}</p>
        </div>
      </section>
    </div>
  </div>

  <!-- Loading or Error State -->
  <div v-else-if="loadError" class="error-container card" role="alert">
    <h3>Could not load the problem</h3>
    <p>{{ loadError }}</p>
    <router-link to="/problems" class="primary-btn">Back to Practice</router-link>
  </div>
  <div v-else class="loading-container">
    <div class="spinner"></div>
    <p>Loading problem workspace…</p>
  </div>
</template>

<script setup>
import { computed, nextTick, onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import { api } from '../services/api'

const route = useRoute()
const problem = ref(null)
const language = ref('python')
const code = ref('')
const hints = ref([])
const hintError = ref('')
const hintBusy = ref(false)
const runResult = ref(null)
const submitResult = ref(null)
const requestError = ref('')
const loadError = ref('')
const busy = ref(false)
const action = ref('')
const activeTab = ref('description')
const copiedIndex = ref(null)

const gutterRef = ref(null)
const textareaRef = ref(null)

const lineCount = computed(() => {
  return Math.max(1, (code.value || '').split('\n').length)
})

const hasAnalysisContent = computed(() => {
  if (!problem.value) return false
  return Boolean(
    problem.value.core_concept ||
    problem.value.expected_approach ||
    problem.value.time_complexity ||
    problem.value.space_complexity ||
    problem.value.common_mistake ||
    problem.value.edge_cases
  )
})

function getLanguageSymbol(lang) {
  const map = { python: '🐍', javascript: '🟨', java: '☕', c: '©️', cpp: '⚡' }
  return map[lang] || '💻'
}

function syncScroll(e) {
  if (gutterRef.value) {
    gutterRef.value.scrollTop = e.target.scrollTop
  }
}

function handleKeydown(e) {
  if (e.key === 'Tab') {
    e.preventDefault()
    const textarea = e.target
    const start = textarea.selectionStart
    const end = textarea.selectionEnd
    code.value = code.value.substring(0, start) + '    ' + code.value.substring(end)
    nextTick(() => {
      textarea.selectionStart = textarea.selectionEnd = start + 4
    })
  } else if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
    e.preventDefault()
    if (!busy.value && code.value.trim()) {
      runCode()
    }
  }
}

function copyTestCase(input, output, index) {
  const formatted = `Input:\n${input}\n\nExpected Output:\n${output}`
  navigator.clipboard.writeText(formatted)
  copiedIndex.value = index
  setTimeout(() => { copiedIndex.value = null }, 2000)
}

function resetStarterCode() {
  if (window.confirm('Reset code to starter template? Any unsaved edits will be lost.')) {
    code.value = problem.value?.starter_code || ''
  }
}

async function handleLanguageChange() {
  await loadProblem()
}

async function loadProblem() {
  loadError.value = ''
  try {
    const response = await api.get(`/problems/${route.params.id}`, { params: { language: language.value } })
    problem.value = response.data
    code.value = response.data.starter_code || ''
    runResult.value = null
    submitResult.value = null
  } catch (error) {
    loadError.value = error.response?.data?.detail || 'Could not load the problem.'
  }
}

async function getHint() {
  hintError.value = ''
  hintBusy.value = true
  try {
    const response = await api.get(`/problems/${route.params.id}/hints/${hints.value.length + 1}`)
    hints.value.push(response.data)
  } catch (error) {
    hintError.value = error.response?.data?.detail || 'Could not load the hint.'
  } finally {
    hintBusy.value = false
  }
}

async function runCode() {
  busy.value = true
  action.value = 'run'
  requestError.value = ''
  submitResult.value = null
  try {
    const res = await api.post('/submissions/run', {
      problem_id: Number(route.params.id),
      language: language.value,
      source_code: code.value,
    })
    runResult.value = res.data
  } catch (error) {
    requestError.value = error.response?.data?.detail || 'Could not run this solution.'
  } finally {
    busy.value = false
    action.value = ''
  }
}

async function submitCode() {
  busy.value = true
  action.value = 'submit'
  requestError.value = ''
  runResult.value = null
  try {
    const res = await api.post('/submissions', {
      problem_id: Number(route.params.id),
      language: language.value,
      source_code: code.value,
      hints_used: hints.value.length,
    })
    submitResult.value = res.data
    if (submitResult.value?.status === 'accepted' && problem.value) {
      problem.value.is_solved = true
    }
  } catch (error) {
    requestError.value = error.response?.data?.detail || 'Could not submit this solution.'
  } finally {
    busy.value = false
    action.value = ''
  }
}

onMounted(loadProblem)
</script>

<style scoped>
.ide-container {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

/* Header */
.ide-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 14px 20px;
  background: #fff;
  border: 1px solid #dce4df;
  border-radius: 12px;
  gap: 16px;
  flex-wrap: wrap;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}

.back-nav {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  color: #175b45;
  font-size: 13px;
  font-weight: 700;
  text-decoration: none;
  padding: 4px 8px;
  border-radius: 6px;
  transition: background-color 0.15s;
}

.back-nav:hover {
  background: #f0f6f2;
}

.nav-divider {
  color: #cbd5d1;
  font-size: 14px;
}

.problem-title {
  margin: 0;
  font-size: 18px;
  color: #183e33;
  font-weight: 800;
  display: flex;
  align-items: center;
  gap: 6px;
}

.problem-num {
  color: #698078;
  font-weight: 600;
}

.header-tags {
  display: flex;
  align-items: center;
  gap: 6px;
  flex-wrap: wrap;
}

.tag-pill {
  font-size: 11px;
  font-weight: 700;
  padding: 3px 8px;
  border-radius: 6px;
  text-transform: capitalize;
}

.pattern-pill {
  background: #e4f1ec;
  color: #175b45;
}

.topic-pill {
  background: #f0f4f2;
  color: #4a5c54;
}

.difficulty-pill.easy {
  background: #d1fae5;
  color: #065f46;
}

.difficulty-pill.medium {
  background: #fef3c7;
  color: #92400e;
}

.difficulty-pill.hard {
  background: #fee2e2;
  color: #991b1b;
}
.difficulty-pill.advanced {
  background: #ede9fe;
  color: #5b21b6;
}

.solved-pill {
  background: #ecfdf5;
  color: #059669;
  border: 1px solid #a7f3d0;
}

.runtime-limits {
  display: flex;
  gap: 8px;
}

.limit-chip {
  font-size: 11px;
  font-weight: 600;
  padding: 4px 10px;
  border-radius: 6px;
  background: #f4f7f5;
  color: #5d6a66;
  border: 1px solid #dce4df;
}

/* Split Workbench */
.ide-workbench {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.15fr);
  gap: 16px;
  align-items: stretch;
}

/* Left Pane */
.left-pane {
  display: flex;
  flex-direction: column;
  background: #fff;
  border: 1px solid #dce4df;
  border-radius: 12px;
  overflow: hidden;
  height: calc(100vh - 170px);
  min-height: 620px;
}

.pane-nav {
  display: flex;
  background: #f7faf8;
  border-bottom: 1px solid #dce4df;
  overflow-x: auto;
}

.pane-tab {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 12px 18px;
  background: transparent;
  border: 0;
  border-bottom: 2px solid transparent;
  color: #5d6a66;
  font-size: 13px;
  font-weight: 700;
  cursor: pointer;
  white-space: nowrap;
  transition: all 0.15s;
}

.pane-tab:hover {
  color: #175b45;
  background: #f0f6f2;
}

.pane-tab.active {
  color: #175b45;
  background: #fff;
  border-bottom-color: #175b45;
}

.tab-badge {
  font-size: 10px;
  padding: 2px 6px;
  border-radius: 10px;
  background: #eef2ef;
  color: #4a5c54;
}

.pane-tab.active .tab-badge {
  background: #e4f1ec;
  color: #175b45;
}

.pane-scrollable {
  flex: 1;
  overflow-y: auto;
  padding: 20px 24px;
}

.statement-body {
  margin-bottom: 20px;
}

.statement-paragraph {
  margin: 0;
  font-size: 15px;
  line-height: 1.7;
  color: #1e2d27;
}

.content-block {
  margin-top: 20px;
}

.block-label {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 8px;
}

.label-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #175b45;
}

.block-label h4 {
  margin: 0;
  font-size: 12px;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  color: #4c5d55;
}

.code-preview {
  margin: 0;
  padding: 12px 16px;
  background: #f8faf9;
  border: 1px solid #dce4df;
  border-radius: 8px;
  color: #21352c;
  font-family: 'Fira Code', Consolas, Monaco, monospace;
  font-size: 13px;
  line-height: 1.55;
  white-space: pre-wrap;
}

.constraints-preview {
  background: #fdfefe;
  border-left: 3px solid #175b45;
}

/* Example Cards */
.test-case-card {
  margin-top: 10px;
  padding: 14px 16px;
  border: 1px solid #dce4df;
  border-radius: 8px;
  background: #fff;
}

.case-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
  font-size: 13px;
  color: #183e33;
}

.copy-btn {
  padding: 3px 8px;
  border-radius: 4px;
  background: #f0f4f2;
  border: 1px solid #dce4df;
  color: #4c5d55;
  font-size: 11px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.15s;
}

.copy-btn:hover {
  background: #e4f1ec;
  color: #175b45;
}

.case-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}

.case-sublabel {
  display: block;
  font-size: 11px;
  font-weight: 700;
  color: #6d7b74;
  margin-bottom: 4px;
}

.case-pre {
  margin: 0;
  padding: 8px 12px;
  border-radius: 6px;
  background: #f8faf9;
  border: 1px solid #e1e8e3;
  color: #1e2d27;
  font-family: 'Fira Code', Consolas, Monaco, monospace;
  font-size: 12px;
  line-height: 1.5;
  white-space: pre-wrap;
}

/* Hints Flow */
.tab-intro {
  margin-bottom: 18px;
}

.tab-intro h3 {
  margin: 0 0 6px;
  font-size: 17px;
  color: #183e33;
}

.tab-intro p {
  margin: 0;
  font-size: 13px;
  color: #5d6a66;
}

.hints-flow {
  display: grid;
  gap: 12px;
  margin-bottom: 18px;
}

.hint-card {
  padding: 14px 16px;
  border-radius: 8px;
  background: #f9fbf9;
  border: 1px solid #d7e6dc;
  border-left: 3px solid #175b45;
}

.hint-tag {
  display: inline-block;
  font-size: 11px;
  font-weight: 800;
  color: #175b45;
  margin-bottom: 6px;
}

.hint-text {
  margin: 0;
  font-size: 13px;
  color: #263830;
  line-height: 1.6;
}

.empty-hints-note {
  color: #66756e;
  font-size: 13px;
  margin-bottom: 16px;
}

.unlock-btn {
  padding: 10px 18px;
  border-radius: 6px;
  font-size: 13px;
  font-weight: 700;
  background: #175b45;
  color: #fff;
  border: 0;
  cursor: pointer;
  transition: background-color 0.15s;
}

.unlock-btn:hover {
  background: #114232;
}

/* Analysis */
.analysis-box {
  padding: 14px 16px;
  border-radius: 8px;
  background: #f7faf8;
  border: 1px solid #dce4df;
  margin-bottom: 14px;
}

.analysis-box h4 {
  margin: 0 0 6px;
  font-size: 13px;
  color: #183e33;
}

.analysis-box p {
  margin: 0;
  font-size: 13px;
  color: #3f554c;
  line-height: 1.6;
}

.warning-box {
  border-color: #fed7aa;
  background: #fffbeb;
}

.warning-box h4 {
  color: #b45309;
}

.info-box {
  border-color: #bae6fd;
  background: #f0f9ff;
}

.info-box h4 {
  color: #0369a1;
}

.complexity-container {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  margin-bottom: 14px;
}

.complexity-item {
  display: grid;
  gap: 4px;
  padding: 10px 14px;
  border-radius: 8px;
  background: #f4f7f5;
  border: 1px solid #dce4df;
}

.comp-label {
  font-size: 11px;
  color: #6d7b74;
}

.complexity-item strong {
  font-size: 14px;
  color: #175b45;
  font-family: 'Fira Code', Consolas, monospace;
}

/* Right Pane: Code Editor */
.right-pane {
  display: flex;
  flex-direction: column;
  background: #0f172a;
  border: 1px solid #1e293b;
  border-radius: 12px;
  overflow: hidden;
  height: calc(100vh - 170px);
  min-height: 620px;
}

.editor-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 16px;
  background: #1e293b;
  border-bottom: 1px solid #334155;
}

.lang-picker-group {
  display: flex;
  align-items: center;
  gap: 8px;
}

.lang-symbol {
  font-size: 16px;
}

.lang-picker-group select {
  min-height: 32px;
  padding: 0 10px;
  border-radius: 6px;
  border: 1px solid #475569;
  background: #0f172a;
  color: #f8fafc;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  outline: none;
}

.editor-shortcuts {
  display: flex;
  align-items: center;
  gap: 12px;
}

.toolbar-btn {
  padding: 5px 10px;
  border-radius: 6px;
  background: transparent;
  border: 1px solid #475569;
  color: #cbd5e1;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.15s;
}

.toolbar-btn:hover {
  background: #334155;
  color: #fff;
}

.hotkey-pill {
  font-size: 11px;
  color: #94a3b8;
  background: rgba(255, 255, 255, 0.06);
  padding: 3px 8px;
  border-radius: 4px;
  font-family: monospace;
}

/* Editor Workspace with Line Gutter */
.editor-workspace {
  flex: 1;
  display: flex;
  position: relative;
  overflow: hidden;
  background: #0f172a;
}

.line-gutter {
  width: 48px;
  padding: 16px 10px 16px 0;
  text-align: right;
  background: #0b1120;
  border-right: 1px solid #1e293b;
  color: #475569;
  font-family: 'Fira Code', Consolas, Monaco, monospace;
  font-size: 13px;
  line-height: 1.6;
  user-select: none;
  overflow: hidden;
}

.gutter-num {
  height: 20.8px;
}

#code-editor {
  flex: 1;
  height: 100%;
  padding: 16px;
  border: 0;
  background: #0f172a;
  color: #e2e8f0;
  font-family: 'Fira Code', Consolas, Monaco, monospace;
  font-size: 13px;
  line-height: 1.6;
  tab-size: 4;
  resize: none;
  outline: none;
  overflow-y: auto;
  white-space: pre;
}

/* Editor Action Control Bar */
.editor-control-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 18px;
  background: #1e293b;
  border-top: 1px solid #334155;
  gap: 14px;
}

.status-zone {
  display: flex;
  align-items: center;
  gap: 8px;
}

.idle-label {
  font-size: 12px;
  color: #94a3b8;
}

.busy-pill {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-size: 12px;
  color: #38bdf8;
  font-weight: 600;
}

.verdict-pill {
  font-size: 12px;
  font-weight: 700;
  padding: 3px 8px;
  border-radius: 4px;
  text-transform: capitalize;
}

.verdict-pill.accepted {
  background: rgba(16, 185, 129, 0.2);
  color: #34d399;
}

.verdict-pill.wrong_answer {
  background: rgba(239, 68, 68, 0.2);
  color: #f87171;
}

.btn-cluster {
  display: flex;
  align-items: center;
  gap: 10px;
}

.exec-btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 9px 18px;
  border-radius: 6px;
  font-size: 13px;
  font-weight: 700;
  cursor: pointer;
  border: 0;
  transition: all 0.15s;
}

.run-code-btn {
  background: #334155;
  color: #f8fafc;
  border: 1px solid #475569;
}

.run-code-btn:hover {
  background: #475569;
}

.submit-code-btn {
  background: #10b981;
  color: #fff;
  box-shadow: 0 2px 8px rgba(16, 185, 129, 0.25);
}

.submit-code-btn:hover {
  background: #059669;
}

.exec-btn:disabled {
  opacity: 0.55;
  cursor: not-allowed;
}

/* Console Drawer */
.console-drawer {
  background: #0b1120;
  border-top: 1px solid #1e293b;
  max-height: 240px;
  overflow-y: auto;
  padding: 14px 18px;
}

.deck-card {
  padding: 12px 14px;
  border-radius: 8px;
  background: #111827;
  border: 1px solid #1f2937;
}

.deck-card.accepted {
  border-color: rgba(16, 185, 129, 0.4);
}

.deck-card.wrong_answer,
.deck-card.system_error {
  border-color: rgba(239, 68, 68, 0.4);
}

.deck-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}

.deck-title-group {
  display: flex;
  align-items: center;
  gap: 10px;
}

.deck-badge {
  font-size: 11px;
  font-weight: 800;
  padding: 3px 8px;
  border-radius: 4px;
  letter-spacing: 0.5px;
}

.deck-badge.accepted {
  background: #065f46;
  color: #34d399;
}

.deck-badge.wrong_answer,
.deck-badge.system_error {
  background: #7f1d1d;
  color: #f87171;
}

.deck-metrics {
  font-size: 12px;
  color: #cbd5e1;
}

.deck-time {
  font-size: 11px;
  color: #94a3b8;
}

.deck-message {
  margin: 0;
  font-family: 'Fira Code', Consolas, monospace;
  font-size: 12px;
  color: #e2e8f0;
  line-height: 1.5;
  white-space: pre-wrap;
}

.deck-category {
  margin: 8px 0 0;
  font-size: 12px;
  color: #fca5a5;
}

.deck-error {
  color: #f87171;
  font-size: 12px;
  margin: 6px 0 0;
}

.error-text {
  color: #b91c1c;
  font-size: 12px;
  margin-top: 8px;
}

/* Spinner */
.spinner {
  width: 14px;
  height: 14px;
  border: 2px solid rgba(255, 255, 255, 0.25);
  border-top-color: #38bdf8;
  border-radius: 50%;
  animation: spin 0.7s linear infinite;
  display: inline-block;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

/* Loading / Error states */
.loading-container,
.error-container {
  padding: 60px 20px;
  text-align: center;
}

.loading-container .spinner {
  width: 28px;
  height: 28px;
  border-top-color: #175b45;
  border-width: 3px;
  margin-bottom: 12px;
}

/* Responsive */
@media (max-width: 960px) {
  .ide-workbench {
    grid-template-columns: 1fr;
  }
  .left-pane,
  .right-pane {
    height: auto;
    min-height: 500px;
  }
  .case-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 600px) {
  .ide-header {
    flex-direction: column;
    align-items: flex-start;
  }
  .header-left {
    flex-direction: column;
    align-items: flex-start;
  }
  .editor-control-bar {
    flex-direction: column;
    align-items: stretch;
  }
  .btn-cluster {
    width: 100%;
  }
  .btn-cluster button {
    flex: 1;
    justify-content: center;
  }
}
</style>
