import { createRouter, createWebHistory } from 'vue-router'
import AdminView from '@/views/AdminView.vue'
import StudentView from '@/views/StudentView.vue'
import CompanyView from '@/views/CompanyView.vue'
import LandingView from '@/views/LandingView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'Landing',
      component: LandingView,
    },
    {
      path: '/admin',
      name: 'Admin',
      component: AdminView,
    },
    {
      path: '/company',
      name: 'Company',
      component: CompanyView,
    },
    {
      path: '/student',
      name: 'Student',
      component: StudentView,
    },
  ],
})

export default router
