import { createRouter, createWebHistory } from 'vue-router'
import HomePage from '../views/HomePage.vue'
import RazasPage from '../views/RazasPage.vue'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: HomePage
  },
  {
    path: '/razas',
    name: 'Razas',
    component: RazasPage
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router