/**
 * API client for IceNet Fleet Management
 */
import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1'

export const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Request interceptor
api.interceptors.request.use(
  (config) => {
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Response interceptor
api.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('API Error:', error)
    return Promise.reject(error)
  }
)

// Vehicle API
export const vehicleApi = {
  getAll: () => api.get('/vehicles'),
  getById: (id: number) => api.get(`/vehicles/${id}`),
  create: (data: any) => api.post('/vehicles', data),
  update: (id: number, data: any) => api.patch(`/vehicles/${id}`, data),
  delete: (id: number) => api.delete(`/vehicles/${id}`),
}

// Maintenance API
export const maintenanceApi = {
  getRecords: (vehicleId?: number) =>
    api.get('/maintenance/records', { params: { vehicle_id: vehicleId } }),
  getSchedules: (vehicleId?: number) =>
    api.get('/maintenance/schedules', { params: { vehicle_id: vehicleId } }),
  createRecord: (data: any) => api.post('/maintenance/records', data),
  createSchedule: (data: any) => api.post('/maintenance/schedules', data),
  updateRecord: (id: number, data: any) => api.patch(`/maintenance/records/${id}`, data),
  updateSchedule: (id: number, data: any) => api.patch(`/maintenance/schedules/${id}`, data),
  deleteRecord: (id: number) => api.delete(`/maintenance/records/${id}`),
  deleteSchedule: (id: number) => api.delete(`/maintenance/schedules/${id}`),
}

// Parts API
export const partsApi = {
  getAll: (lowStock?: boolean) => api.get('/parts', { params: { low_stock: lowStock } }),
  getById: (id: number) => api.get(`/parts/${id}`),
  getUsage: (vehicleId?: number, partId?: number) =>
    api.get('/parts/usage/records', { params: { vehicle_id: vehicleId, part_id: partId } }),
  create: (data: any) => api.post('/parts', data),
  update: (id: number, data: any) => api.patch(`/parts/${id}`, data),
  delete: (id: number) => api.delete(`/parts/${id}`),
  recordUsage: (data: any) => api.post('/parts/usage', data),
}

// Expense API
export const expenseApi = {
  getAll: (params?: any) => api.get('/expenses', { params }),
  getById: (id: number) => api.get(`/expenses/${id}`),
  getSummary: (vehicleId?: number, days?: number) =>
    api.get('/expenses/analytics/summary', { params: { vehicle_id: vehicleId, days } }),
  create: (data: any) => api.post('/expenses', data),
  update: (id: number, data: any) => api.patch(`/expenses/${id}`, data),
  delete: (id: number) => api.delete(`/expenses/${id}`),
}

// Dashboard API
export const dashboardApi = {
  getOverview: () => api.get('/dashboard/overview'),
  getRecentActivity: (limit?: number) =>
    api.get('/dashboard/recent-activity', { params: { limit } }),
}

// Reminder API
export const reminderApi = {
  getAll: (vehicleId?: number, activeOnly?: boolean) =>
    api.get('/reminders', { params: { vehicle_id: vehicleId, active_only: activeOnly } }),
  getById: (id: number) => api.get(`/reminders/${id}`),
  create: (data: any) => api.post('/reminders', data),
  update: (id: number, data: any) => api.patch(`/reminders/${id}`, data),
  delete: (id: number) => api.delete(`/reminders/${id}`),
  complete: (id: number) => api.post(`/reminders/${id}/complete`),
}

// Document API
export const documentApi = {
  getAll: (vehicleId?: number, type?: string) =>
    api.get('/documents', { params: { vehicle_id: vehicleId, document_type: type } }),
  getById: (id: number) => api.get(`/documents/${id}`),
  create: (data: any) => api.post('/documents', data),
  update: (id: number, data: any) => api.patch(`/documents/${id}`, data),
  delete: (id: number) => api.delete(`/documents/${id}`),
}

export default api
