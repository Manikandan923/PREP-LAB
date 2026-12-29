<template><div class="app"><header class="site-header"><router-link class="site-brand" to="/" aria-label="PrepPath home"><span class="site-logo-crop"><img src="/preppath-brand.png" alt="PrepPath" /></span></router-link><nav class="site-nav"><router-link to="/">Dashboard</router-link><router-link to="/problems">Practice</router-link><router-link to="/learn">Learn</router-link><router-link to="/" @click="scrollToPortals">Companies</router-link><router-link v-if="authenticated" to="/profile">Profile</router-link><router-link v-else to="/login">Login</router-link><button v-if="authenticated" class="sign-out" @click="signOut">Sign out</button></nav></header><main><router-view/></main></div></template>
<script setup>
import { onMounted, onUnmounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { authState } from './services/api'

const router = useRouter()
const authenticated = ref(authState.isAuthenticated)
let unsubscribe

onMounted(() => {
	unsubscribe = authState.subscribe((value) => { authenticated.value = value })
})

onUnmounted(() => unsubscribe?.())

function signOut() {
	localStorage.removeItem('token')
	authState.setAuthenticated(false)
	router.push('/login')
}

function scrollToPortals() {
	if (router.currentRoute.value.path === '/') {
		requestAnimationFrame(() => document.querySelector('.company-section')?.scrollIntoView({ behavior: 'smooth' }))
	}
}
</script>
