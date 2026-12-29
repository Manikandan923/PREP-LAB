import axios from 'axios';
export const api=axios.create({baseURL:'/api'});
api.interceptors.request.use(c=>{const t=localStorage.getItem('token'); if(t)c.headers.Authorization=`Bearer ${t}`; return c});

const listeners = new Set()

export const authState = {
	isAuthenticated: Boolean(localStorage.getItem('token')),
	subscribe(listener) {
		listeners.add(listener)
		return () => listeners.delete(listener)
	},
	setAuthenticated(value) {
		this.isAuthenticated = value
		listeners.forEach((listener) => listener(value))
	},
}
