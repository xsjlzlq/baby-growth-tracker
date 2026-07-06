import axios from 'axios'
import type { LoginResponse } from '@/types/auth'

const api = axios.create({
  baseURL: 'http://localhost:8003/api/v1',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json'
  }
})

api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => Promise.reject(error)
)

api.interceptors.response.use(
  (response) => response.data,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export const login = async (
  data: { username: string; password: string }
): Promise<LoginResponse> => {
  const response = await api.post<LoginResponse, LoginResponse>(
    '/auth/login/access-token',
    new URLSearchParams({
      username: data.username,
      password: data.password
    }),
    {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    }
  )
  return response as LoginResponse
}

export const register = (data: {
  email: string
  username: string
  password: string
}) => api.post('/auth/register', data)

export const getCurrentUser = () => api.get('/users/me')
export const updateCurrentUser = (data: any) => api.put('/users/me', data)
export const deleteCurrentUser = () => api.delete('/users/me')

export const getBabies = (skip = 0, limit = 100) =>
  api.get('/babies/', { params: { skip, limit } })
export const getBaby = (id: number) => api.get(`/babies/${id}`)
export const createBaby = (data: any) => api.post('/babies/', data)
export const updateBaby = (id: number, data: any) => api.put(`/babies/${id}`, data)
export const deleteBaby = (id: number) => api.delete(`/babies/${id}`)

export const getGrowthRecords = (skip = 0, limit = 100) =>
  api.get('/records/', { params: { skip, limit } })
export const getGrowthRecord = (id: number) => api.get(`/records/${id}`)
export const createGrowthRecord = (data: any) => api.post('/records/', data)
export const updateGrowthRecord = (id: number, data: any) =>
  api.put(`/records/${id}`, data)
export const deleteGrowthRecord = (id: number) => api.delete(`/records/${id}`)
export const getGrowthChartData = (babyId: number) => api.get(`/records/chart/${babyId}`)

export const getVaccinations = (skip = 0, limit = 100) =>
  api.get('/vaccinations/', { params: { skip, limit } })
export const getVaccination = (id: number) => api.get(`/vaccinations/${id}`)
export const createVaccination = (data: any) => api.post('/vaccinations/', data)
export const updateVaccination = (id: number, data: any) =>
  api.put(`/vaccinations/${id}`, data)
export const deleteVaccination = (id: number) => api.delete(`/vaccinations/${id}`)

export const getGrowthSummary = (babyId: number) =>
  api.get(`/reports/growth-summary/${babyId}`)

export const getBabyPhotos = (babyId: number, skip = 0, limit = 100) =>
  api.get('/photos/', { params: { baby_id: babyId, skip, limit } })

export const uploadBabyPhoto = (
  babyId: number,
  file: File,
  title?: string,
  description?: string,
  photoDate?: string
) => {
  const formData = new FormData()
  formData.append('baby_id', String(babyId))
  formData.append('file', file)
  if (title) {
    formData.append('title', title)
  }
  if (description) {
    formData.append('description', description)
  }
  if (photoDate) {
    formData.append('photo_date', photoDate)
  }

  return api.post('/photos/', formData, {
    headers: {
      'Content-Type': 'multipart/form-data'
    }
  })
}

export const deleteBabyPhoto = (id: number) => api.delete(`/photos/${id}`)

export default api
