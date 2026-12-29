<template>
  <section class="account-page">
    <div class="account-intro">
      <p class="eyebrow">INFOSYS PREP LAB</p>
      <h1>{{ isRegistering ? 'Start your practice journey.' : 'Welcome back.' }}</h1>
      <p>{{ isRegistering ? 'Create an account to save your progress and work through the question bank.' : 'Sign in to continue your coding practice and track your progress.' }}</p>
    </div>

    <form class="account-form" @submit.prevent="submit">
      <h2>{{ isRegistering ? 'Create account' : 'Log in' }}</h2>
      <label v-if="isRegistering" for="account-name">Full name</label>
      <input v-if="isRegistering" id="account-name" v-model.trim="name" type="text" autocomplete="name" placeholder="Your name" maxlength="120" required />
      <label for="account-email">Email address</label>
      <input id="account-email" v-model.trim="email" type="email" autocomplete="email" placeholder="you@example.com" required />
      <label for="account-password">Password</label>
      <div class="password-field">
        <input id="account-password" v-model="password" :type="passwordVisible ? 'text' : 'password'" :autocomplete="isRegistering ? 'new-password' : 'current-password'" :minlength="isRegistering ? 8 : undefined" placeholder="At least 8 characters" required />
        <button class="password-toggle" type="button" :aria-label="passwordVisible ? 'Hide password' : 'Show password'" @click="passwordVisible = !passwordVisible">{{ passwordVisible ? 'Hide' : 'Show' }}</button>
      </div>
      <RouterLink v-if="!isRegistering" class="forgot-password-link" to="/forgot-password">Forgot password?</RouterLink>
      <p v-if="message" class="form-message" role="alert">{{ message }}</p>
      <button class="submit-button" type="submit" :disabled="busy">{{ busy ? 'Please wait…' : isRegistering ? 'Create account' : 'Log in' }}</button>
      <p class="mode-prompt">{{ isRegistering ? 'Already have an account?' : 'New to Infosys Prep Lab?' }} <button class="mode-button" type="button" @click="toggleMode">{{ isRegistering ? 'Log in' : 'Create an account' }}</button></p>
    </form>
  </section>
</template>

<script setup>
import { ref } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { api, authState } from '../services/api'

const router = useRouter()
const isRegistering = ref(false)
const passwordVisible = ref(false)
const name = ref('')
const email = ref('')
const password = ref('')
const message = ref('')
const busy = ref(false)

function toggleMode() {
  isRegistering.value = !isRegistering.value
  message.value = ''
}

async function submit() {
  message.value = ''
  busy.value = true
  try {
    const response = await api.post(
      isRegistering.value ? '/auth/register' : '/auth/login',
      isRegistering.value
        ? { name: name.value, email: email.value, password: password.value }
        : { email: email.value, password: password.value },
    )
    localStorage.setItem('token', response.data.access_token)
    authState.setAuthenticated(true)
    await router.push('/')
  } catch (error) {
    const detail = error.response?.data?.detail
    if (isRegistering.value && error.response?.status === 409) {
      isRegistering.value = false
      password.value = ''
      message.value = 'An account already exists for this email. Log in with its existing password.'
      return
    }
    message.value = typeof detail === 'string'
      ? detail
      : error.response?.status >= 500
        ? 'The account service cannot reach its database. Your account was not saved; please try again later.'
      : isRegistering.value
        ? 'Could not create the account. Check the details and try again.'
        : 'Could not log in. Check your email and password.'
  } finally {
    busy.value = false
  }
}
</script>

<style scoped>
.account-page{display:grid;grid-template-columns:minmax(0,1fr) minmax(320px,440px);align-items:center;gap:clamp(36px,8vw,112px);max-width:960px;min-height:min(680px,calc(100vh - 150px));margin:0 auto}.account-intro{max-width:440px}.account-intro h1{margin:14px 0;color:#163b31;font-size:42px;line-height:1.12}.account-intro>p:last-child{max-width:390px;color:#58655f;line-height:1.65}.account-form{display:grid;gap:10px;padding:28px;border:1px solid #dce4df;border-radius:8px;background:#fff}.account-form h2{margin:0 0 10px;color:#183e33;font-size:24px}.account-form label{margin-top:5px;color:#35443e;font-size:13px;font-weight:700}.account-form input{width:100%;min-height:44px;padding:10px 12px;border:1px solid #cbd5d1;border-radius:5px;background:#fff;color:#172033;font:inherit}.account-form input:focus{border-color:#2b765c;outline:2px solid #2b765c33}.submit-button{min-height:44px;margin-top:8px;border-radius:5px;background:#175b45}.submit-button:disabled{cursor:wait;opacity:.65}.form-message{margin:4px 0;color:#a12622;font-size:14px}.mode-prompt{margin:8px 0 0;color:#58655f;font-size:14px;text-align:center}.mode-button{padding:0;background:transparent;color:#175b45;font:inherit;font-weight:700}@media(max-width:700px){.account-page{grid-template-columns:1fr;align-content:center;gap:28px;padding:28px 0}.account-intro h1{font-size:34px}.account-form{padding:22px}}
.password-field{display:flex;gap:8px}.password-field input{flex:1;min-width:0}.password-toggle{flex:0 0 64px;padding:0 10px;border:1px solid #cbd5d1;border-radius:5px;background:#fff;color:#175b45;font:inherit;font-size:13px;font-weight:700}.password-toggle:focus{border-color:#2b765c;outline:2px solid #2b765c33}.forgot-password-link{justify-self:end;color:#175b45;font-size:13px;font-weight:700;text-decoration:none}.forgot-password-link:hover{text-decoration:underline}
</style>
