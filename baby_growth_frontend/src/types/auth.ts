export interface User {
  id: number
  username: string
  email: string
}

export interface LoginForm {
  username: string
  password: string
}

export interface LoginResponse {
  access_token: string
  token_type: string
}

export interface RegisterForm {
  username: string
  email: string
  password: string
}
