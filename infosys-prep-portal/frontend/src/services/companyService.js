import { api } from './api'

const companyLogoUrls = {
  infosys: 'https://cdn.simpleicons.org/infosys',
  tcs: 'https://cdn.simpleicons.org/tcs',
  accenture: 'https://cdn.simpleicons.org/accenture',
  capgemini: 'https://www.google.com/s2/favicons?domain=capgemini.com&sz=128',
  cognizant: 'https://www.google.com/s2/favicons?domain=cognizant.com&sz=128',
  wipro: 'https://cdn.simpleicons.org/wipro',
}

export function companyLogoUrl(slug) {
  return companyLogoUrls[slug] || ''
}

export const companyService = {
  async list() {
    return (await api.get('/companies')).data
  },
  async get(slug) {
    return (await api.get(`/companies/${encodeURIComponent(slug)}`)).data
  },
  async listProblems(slug, params) {
    return (await api.get(`/companies/${encodeURIComponent(slug)}/problems`, { params })).data
  },
}
