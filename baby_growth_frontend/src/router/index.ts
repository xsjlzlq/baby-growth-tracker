import { createRouter, createWebHistory } from 'vue-router'
import Dashboard from '@/views/dashboard/Dashboard.vue'

const routes = [
  {
    path: '/',
    redirect: '/dashboard'
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: Dashboard,
    meta: { requiresAuth: true }
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/auth/Login.vue')
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('@/views/auth/Register.vue')
  },
  {
    path: '/babies',
    name: 'BabyList',
    component: () => import('@/views/baby/BabyList.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/babies/add',
    name: 'AddBaby',
    component: () => import('@/views/baby/AddBaby.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/babies/:id',
    name: 'BabyProfile',
    component: () => import('@/views/baby/BabyProfile.vue'),
    props: true,
    meta: { requiresAuth: true }
  },
  {
    path: '/babies/edit/:id',
    name: 'EditBaby',
    component: () => import('@/views/baby/EditBaby.vue'),
    props: true,
    meta: { requiresAuth: true }
  },
  {
    path: '/records/add',
    name: 'AddRecord',
    component: () => import('@/views/records/AddRecord.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/records/edit/:id',
    name: 'EditRecord',
    component: () => import('@/views/records/EditRecord.vue'),
    props: true,
    meta: { requiresAuth: true }
  },
  {
    path: '/records/list',
    name: 'GrowthRecords',
    component: () => import('@/views/records/GrowthRecords.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/records/report/:babyId',
    name: 'GrowthReport',
    component: () => import('@/views/records/GrowthReport.vue'),
    props: true,
    meta: { requiresAuth: true }
  },
  {
    path: '/photos/:babyId',
    name: 'PhotoGallery',
    component: () => import('@/views/photo/PhotoGallery.vue'),
    props: true,
    meta: { requiresAuth: true }
  },
  {
    path: '/photos/upload/:babyId',
    name: 'PhotoUpload',
    component: () => import('@/views/photo/PhotoUpload.vue'),
    props: true,
    meta: { requiresAuth: true }
  },
  {
    path: '/chart/:babyId',
    name: 'GrowthChart',
    component: () => import('@/views/chart/GrowthChart.vue'),
    props: true,
    meta: { requiresAuth: true }
  },
  {
    path: '/vaccinations/add',
    name: 'AddVaccination',
    component: () => import('@/views/vaccination/AddVaccination.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/vaccinations/edit/:id',
    name: 'EditVaccination',
    component: () => import('@/views/vaccination/EditVaccination.vue'),
    props: true,
    meta: { requiresAuth: true }
  },
  {
    path: '/vaccinations/list',
    name: 'VaccinationRecords',
    component: () => import('@/views/vaccination/VaccinationRecords.vue'),
    meta: { requiresAuth: true }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, _from, next) => {
  const token = localStorage.getItem('token')

  if (to.meta?.requiresAuth && !token) {
    next('/login')
    return
  }

  if ((to.path === '/login' || to.path === '/register') && token) {
    next('/dashboard')
    return
  }

  next()
})

export default router
