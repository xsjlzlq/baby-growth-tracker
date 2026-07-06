import { computed, ref } from 'vue'
import { defineStore } from 'pinia'
import { login, register } from '@/services/api'
import type { LoginForm, LoginResponse, RegisterForm, User } from '@/types/auth'

export const useAuthStore = defineStore('auth', () => {
  const user = ref<User | null>(null)
  const token = ref<string | null>(localStorage.getItem('token'))
  const isLoading = ref(false)

  const isAuthenticated = computed(() => !!token.value)

  const loginUser = async (loginData: LoginForm): Promise<LoginResponse> => {
    isLoading.value = true
    try {
      const response = await login(loginData)
      token.value = response.access_token
      localStorage.setItem('token', response.access_token)
      user.value = {
        id: 0,
        username: loginData.username,
        email: ''
      }
      return response
    } finally {
      isLoading.value = false
    }
  }

  const registerUser = async (registerData: RegisterForm): Promise<any> => {
    isLoading.value = true
    try {
      return await register(registerData)
    } finally {
      isLoading.value = false
    }
  }

  const logout = () => {
    user.value = null
    token.value = null
    localStorage.removeItem('token')
  }

  const restoreAuth = () => {
    const savedToken = localStorage.getItem('token')
    if (savedToken) {
      token.value = savedToken
      if (!user.value) {
        user.value = {
          id: 0,
          username: 'authenticated-user',
          email: ''
        }
      }
    }
  }

  return {
    user,
    token,
    isLoading,
    isAuthenticated,
    loginUser,
    registerUser,
    logout,
    restoreAuth
  }
})
