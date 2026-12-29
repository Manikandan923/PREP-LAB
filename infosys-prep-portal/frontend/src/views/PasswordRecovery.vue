<template>
  <section class="account-page">
    <div class="account-intro">
      <p class="eyebrow">ACCOUNT RECOVERY</p>
      <h1>{{ isResetting ? 'Choose a new password.' : 'Let’s get you back in.' }}</h1>
      <p>{{ isResetting ? 'Set a new password to continue your practice.' : 'Enter your account email and we’ll send a secure password reset link if it matches an account.' }}</p>
    </div>

    <form v-if="!resetComplete" class="account-form" @submit.prevent="submit">
      <h2>{{ isResetting ? 'Reset password' : 'Forgot password' }}</h2>
      <template v-if="isResetting">
        <label for="new-password">New password</label>
        <input id="new-password" v-model="newPassword" type="password" autocomplete="new-password" minlength="8" placeholder="At least 8 characters" required />
        <label for="confirm-password">Confirm new password</label>
        <input id="confirm-password" v-model="confirmPassword" type="password" autocomplete="new-password" minlength="8" placeholder="Enter the new password again" required />
      </template>
      <template v-else>
        <label for="recovery-email">Email address</label>
        <input id="recovery-email" v-model.trim="email" type="email" autocomplete="email" placeholder="you@example.com" required />
      </template>
      <p v-if="error" class="form-message" role="alert">{{ error }}</p>
      <p v-if="notice" class="form-notice" role="status">{{ notice }}</p>
      <button class="submit-button" type="submit" :disabled="busy">{{ busy ? 'Please wait…' : isResetting ? 'Update password' : 'Send reset link' }}</button>
      <p class="mode-prompt"><RouterLink class="return-link" to="/login">Back to log in</RouterLink></p>
    </form>

    <div v-else class="account-form recovery-success">
      <h2>Password updated</h2>
      <p class="form-notice" role="status">{{ notice }}</p>
      <RouterLink class="submit-button return-button" to="/login">Log in</RouterLink>
    </div>
  </section>
</template>

<script setup>
import { computed, ref } from 'vue'
import { RouterLink, useRoute } from 'vue-router'
import { api } from '../services/api'

const route = useRoute()
const token = computed(() => typeof route.query.token === 'string' ? route.query.token : '')
const isResetting = computed(() => token.value.length > 0)
const email = ref('')
const newPassword = ref('')
const confirmPassword = ref('')
const error = ref('')
const notice = ref('')
const busy = ref(false)
const resetComplete = ref(false)

async function submit() {
  error.value = ''
  notice.value = ''
  if (isResetting.value && newPassword.value !== confirmPassword.value) {
    error.value = 'The passwords do not match.'
    return
  }

  busy.value = true
  try {
    if (isResetting.value) {
      const response = await api.post('/auth/reset-password', {
        token: token.value,
        new_password: newPassword.value,
      })
      notice.value = response.data.message
      resetComplete.value = true
    } else {
      const response = await api.post('/auth/forgot-password', { email: email.value })
      notice.value = response.data.message
    }
  } catch (requestError) {
    error.value = requestError.response?.data?.detail || 'Could not process the password request. Please try again.'
  } finally {
    busy.value = false
  }
}
</script>

<style scoped>
.account-page{display:grid;grid-template-columns:minmax(0,1fr) minmax(320px,440px);align-items:center;gap:clamp(36px,8vw,112px);max-width:960px;min-height:min(680px,calc(100vh - 150px));margin:0 auto}.account-intro{max-width:440px}.account-intro h1{margin:14px 0;color:#163b31;font-size:42px;line-height:1.12}.account-intro>p:last-child{max-width:390px;color:#58655f;line-height:1.65}.account-form{display:grid;gap:10px;padding:28px;border:1px solid #dce4df;border-radius:8px;background:#fff}.account-form h2{margin:0 0 10px;color:#183e33;font-size:24px}.account-form label{margin-top:5px;color:#35443e;font-size:13px;font-weight:700}.account-form input{width:100%;min-height:44px;padding:10px 12px;border:1px solid #cbd5d1;border-radius:5px;background:#fff;color:#172033;font:inherit}.account-form input:focus{border-color:#2b765c;outline:2px solid #2b765c33}.submit-button{min-height:44px;margin-top:8px;border-radius:5px;background:#175b45;color:#fff;text-align:center;text-decoration:none;display:flex;align-items:center;justify-content:center}.submit-button:disabled{cursor:wait;opacity:.65}.form-message{margin:4px 0;color:#a12622;font-size:14px}.form-notice{margin:4px 0;color:#175b45;font-size:14px;line-height:1.5}.mode-prompt{margin:8px 0 0;color:#58655f;font-size:14px;text-align:center}.return-link{color:#175b45;font-weight:700;text-decoration:none}.return-link:hover{text-decoration:underline}.return-button{padding:0 14px}.recovery-success{align-content:start}@media(max-width:700px){.account-page{grid-template-columns:1fr;align-content:center;gap:28px;padding:28px 0}.account-intro h1{font-size:34px}.account-form{padding:22px}}
</style>