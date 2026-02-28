import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/', redirect: '/worlds' },
  { path: '/worlds', name: 'worlds', component: { template: '<div />' } },
  { path: '/worlds/:id', name: 'worldDetail', component: { template: '<div />' } },
  { path: '/books', name: 'books', component: { template: '<div />' } },
  { path: '/characters', name: 'characters', component: { template: '<div />' } },
  { path: '/characters/new', name: 'characterNew', component: { template: '<div />' } },
  { path: '/characters/:id', name: 'characterDetail', component: { template: '<div />' } },
  { path: '/characters/:id/edit', name: 'characterEdit', component: { template: '<div />' } },
  { path: '/locations', name: 'locations', component: { template: '<div />' } },
  { path: '/magic', name: 'magic', component: { template: '<div />' } },
  { path: '/timelines', name: 'timelines', component: { template: '<div />' } },
  { path: '/races', name: 'races', component: { template: '<div />' } },
  { path: '/relationships', name: 'relationships', component: { template: '<div />' } }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router

