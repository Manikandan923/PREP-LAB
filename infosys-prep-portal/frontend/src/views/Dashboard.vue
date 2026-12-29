<template>
  <section class="dashboard-page">
    <section class="hero">
      <div class="hero-copy">
        <p class="eyebrow"><span class="eyebrow-dot"></span> PREPPATH CAREER PREPARATION</p>
        <h1>Make your next career move <span>with confidence.</span></h1>
        <p class="hero-description">A structured place to sharpen coding skills, prepare for company assessments, and track your progress.</p>
        <div class="hero-actions">
          <router-link class="btn hero-primary" to="/problems?track=se">Explore coding practice <span aria-hidden="true">→</span></router-link>
          <router-link class="btn outline-hero-btn" to="/problems?track=interview">Prepare for interviews</router-link>
        </div>
        <div class="hero-assurance">
          <span class="assurance-check" aria-hidden="true">✓</span>
          <span>Learn at your pace. Build skills that last.</span>
        </div>
      </div>
      <div class="hero-side" aria-label="Preparation overview">
        <div class="hero-orbit orbit-one"></div>
        <div class="hero-orbit orbit-two"></div>
        <div class="hero-side-content">
          <span class="hero-side-label">YOUR PREPARATION, ORGANIZED</span>
          <div class="hero-side-icon" aria-hidden="true">✦</div>
          <h2>One clear path.<br />Every next step.</h2>
          <div class="path-steps">
            <div class="path-step">
              <span class="step-number">01</span>
              <span><strong>Practice</strong><small>Build coding confidence</small></span>
              <span class="step-check">✓</span>
            </div>
            <div class="path-step">
              <span class="step-number">02</span>
              <span><strong>Prepare</strong><small>Focus on your target role</small></span>
              <span class="step-check">✓</span>
            </div>
            <div class="path-step">
              <span class="step-number">03</span>
              <span><strong>Progress</strong><small>See how far you've come</small></span>
              <span class="step-arrow">↗</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <CompanyPracticeSection />

    <div class="grid feature-grid">
      <article class="card feature-card">
        <span class="feature-icon hint-icon" aria-hidden="true">✦</span>
        <div><h3>Guided problem solving</h3>
        <p>Progressive hints help you uncover the approach without giving away the answer.</p></div>
      </article>
      <article class="card feature-card">
        <span class="feature-icon test-icon" aria-hidden="true">✓</span>
        <div><h3>Practice that goes deeper</h3>
        <p>Test your solution against edge cases and hidden scenarios.</p></div>
      </article>
      <article class="card feature-card">
        <span class="feature-icon language-icon" aria-hidden="true">&lt;/&gt;</span>
        <div><h3>Your language, your pace</h3>
        <p>Build and test solutions in the languages supported by the practice editor.</p></div>
      </article>
      <article class="card feature-card">
        <span class="feature-icon resume-icon" aria-hidden="true">▤</span>
        <div><h3>Present your strengths</h3>
        <p>Create a polished resume using the Resume Builder in your profile.</p></div>
      </article>
    </div>
  </section>
</template>

<script setup>
import CompanyPracticeSection from '../components/CompanyPracticeSection.vue'
</script>

<style scoped>
.dashboard-page {
  display: grid;
  gap: clamp(32px, 5vw, 64px);
}
.hero {
  position: relative;
  isolation: isolate;
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(330px, 0.85fr);
  gap: clamp(28px, 6vw, 88px);
  align-items: center;
  min-height: 390px;
  overflow: hidden;
  padding: clamp(32px, 5vw, 68px);
  border: 1px solid rgba(148, 163, 184, 0.16);
  border-radius: 24px;
  background:
    radial-gradient(ellipse at 86% 16%, rgba(59, 130, 246, 0.22), transparent 34%),
    linear-gradient(120deg, #07142f 0%, #0b1c3d 58%, #101a43 100%);
  box-shadow: 0 24px 60px rgba(15, 23, 42, 0.17);
}
.hero-copy {
  position: relative;
  z-index: 1;
  max-width: 650px;
}
.hero .eyebrow {
  display: flex;
  align-items: center;
  gap: 9px;
  margin: 0 0 22px;
  color: #8bdcff;
  font-size: 10px;
  letter-spacing: 1.7px;
}
.eyebrow-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: #54d3ff;
  box-shadow: 0 0 14px rgba(84, 211, 255, 0.9);
}
.hero h1 {
  max-width: 630px;
  margin: 0;
  color: #f8fafc;
  font-size: clamp(38px, 5vw, 61px);
  font-weight: 750;
  letter-spacing: -2.6px;
  line-height: 1.05;
}
.hero h1 span {
  color: transparent;
  background: linear-gradient(90deg, #63d6ff 0%, #9a8bff 58%, #d68dff 100%);
  background-clip: text;
  -webkit-background-clip: text;
}
.hero .hero-description {
  max-width: 520px;
  margin: 20px 0 0;
  color: #b7c5dd;
  font-size: 15px;
  line-height: 1.75;
}
.hero-actions {
  display: flex;
  gap: 10px;
  margin-top: 28px;
  flex-wrap: wrap;
}
.hero .hero-primary {
  gap: 12px;
  border: 1px solid #fff;
  background: #f8fafc;
  color: #0b1730;
}
.hero .hero-primary:hover {
  background: #dff6ff;
  box-shadow: 0 8px 26px rgba(68, 195, 255, 0.18);
  transform: translateY(-1px);
}
.outline-hero-btn {
  border: 1px solid rgba(196, 211, 235, 0.3) !important;
  background: rgba(255, 255, 255, 0.055) !important;
  color: #e2e8f0 !important;
}
.outline-hero-btn:hover {
  background: rgba(255, 255, 255, 0.12) !important;
  border-color: rgba(196, 211, 235, 0.55) !important;
}
.hero-assurance {
  display: flex;
  align-items: center;
  gap: 9px;
  margin-top: 25px;
  color: #a7b8d2;
  font-size: 12px;
}
.assurance-check {
  display: grid;
  width: 18px;
  height: 18px;
  place-items: center;
  border: 1px solid rgba(103, 232, 179, 0.4);
  border-radius: 50%;
  background: rgba(16, 185, 129, 0.12);
  color: #6ee7b7;
  font-size: 11px;
}
.hero-side {
  position: relative;
  min-height: 290px;
  overflow: hidden;
  border: 1px solid rgba(167, 193, 231, 0.2);
  border-radius: 20px;
  background: linear-gradient(145deg, rgba(20, 42, 79, 0.95), rgba(17, 29, 65, 0.86));
  box-shadow: inset 0 1px rgba(255, 255, 255, 0.07), 0 18px 48px rgba(3, 10, 28, 0.2);
}
.hero-side-content {
  position: relative;
  z-index: 1;
  padding: 25px clamp(20px, 3vw, 34px);
}
.hero-side-label {
  color: #91a8cc;
  font-size: 9px;
  font-weight: 800;
  letter-spacing: 1.4px;
}
.hero-side-icon {
  display: grid;
  width: 36px;
  height: 36px;
  margin-top: 22px;
  place-items: center;
  border: 1px solid rgba(112, 204, 255, 0.3);
  border-radius: 11px;
  background: linear-gradient(135deg, rgba(14, 165, 233, 0.18), rgba(139, 92, 246, 0.2));
  color: #8be4ff;
  font-size: 18px;
}
.hero-side h2 {
  margin: 13px 0 18px;
  color: #f1f5f9;
  font-size: 20px;
  letter-spacing: -0.5px;
  line-height: 1.28;
}
.path-steps {
  display: grid;
  gap: 8px;
}
.path-step {
  display: grid;
  grid-template-columns: 28px 1fr auto;
  align-items: center;
  gap: 10px;
  min-height: 46px;
  padding: 7px 10px;
  border: 1px solid rgba(166, 189, 221, 0.12);
  border-radius: 10px;
  background: rgba(5, 16, 39, 0.3);
}
.step-number {
  color: #6e8db9;
  font-size: 10px;
  font-weight: 800;
}
.path-step strong,
.path-step small {
  display: block;
}
.path-step strong {
  color: #e7eef9;
  font-size: 11px;
}
.path-step small {
  margin-top: 2px;
  color: #91a3c0;
  font-size: 9px;
}
.step-check {
  color: #62dfba;
  font-size: 12px;
}
.step-arrow {
  color: #95a5ff;
  font-size: 14px;
}
.hero-orbit {
  position: absolute;
  width: 210px;
  height: 210px;
  border: 1px solid rgba(105, 179, 255, 0.12);
  border-radius: 50%;
  pointer-events: none;
}
.orbit-one {
  top: -137px;
  right: -74px;
}
.orbit-two {
  top: -112px;
  right: -49px;
  width: 160px;
  height: 160px;
  border-color: rgba(194, 123, 255, 0.16);
}
.feature-grid {
  margin-top: 0;
}
.feature-grid article {
  padding: 20px;
}
.feature-card {
  display: flex;
  align-items: flex-start;
  gap: 13px;
  border-radius: 14px;
  box-shadow: 0 5px 20px rgba(15, 23, 42, 0.035);
  transition: transform 0.18s ease, box-shadow 0.18s ease;
}
.feature-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 12px 28px rgba(15, 23, 42, 0.08);
}
.feature-icon {
  display: grid;
  width: 36px;
  height: 36px;
  flex: 0 0 auto;
  place-items: center;
  border-radius: 11px;
  font-size: 16px;
  font-weight: 800;
}
.hint-icon { background: #eff6ff; color: #2563eb; }
.test-icon { background: #ecfdf5; color: #059669; }
.language-icon { background: #f5f3ff; color: #7c3aed; font-size: 12px; }
.resume-icon { background: #fff7ed; color: #ea580c; }
.feature-grid h3 {
  margin: 1px 0 6px;
  color: #183e33;
  font-size: 14px;
}
.feature-grid p {
  margin: 0;
  font-size: 12px;
  color: #64748b;
  line-height: 1.5;
}
@media (max-width: 900px) {
  .hero {
    grid-template-columns: minmax(0, 1fr) minmax(270px, 0.8fr);
    gap: 24px;
    padding: 34px;
  }
  .hero h1 {
    font-size: clamp(34px, 5vw, 48px);
    letter-spacing: -1.8px;
  }
}
@media (max-width: 700px) {
  .hero {
    grid-template-columns: 1fr;
    gap: 28px;
    padding: 30px 24px;
  }
  .hero-side {
    min-height: auto;
  }
  .hero-side-content {
    padding: 22px;
  }
  .hero h1 {
    max-width: 520px;
  }
}
@media (max-width: 480px) {
  .hero {
    padding: 27px 20px;
    border-radius: 18px;
  }
  .hero h1 {
    font-size: 37px;
  }
  .hero-actions {
    align-items: stretch;
  }
  .hero-actions .btn {
    justify-content: center;
  }
  .feature-card {
    padding: 16px;
  }
}
</style>
