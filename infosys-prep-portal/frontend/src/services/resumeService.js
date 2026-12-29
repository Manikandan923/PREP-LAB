import { api } from './api'

export const resumeService = {
  async getProfileData() {
    return (await api.get('/profile/resume-data')).data
  },
  async getSavedResume() {
    return (await api.get('/profile/resume')).data
  },
  async saveResume(payload, resumeId = null) {
    const response = resumeId
      ? await api.put(`/profile/resume/${resumeId}`, payload)
      : await api.post('/profile/resume', payload)
    return response.data
  },
  async previewResume(payload) {
    return (await api.post('/profile/resume/preview', payload)).data
  },
  async downloadResume(payload) {
    const response = await api.post('/profile/resume/download', payload, { responseType: 'blob' })
    return {
      blob: response.data,
      disposition: response.headers['content-disposition'] || '',
    }
  },
}
