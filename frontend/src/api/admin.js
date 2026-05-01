import api from './index'
import axios from 'axios'

export const uploadFile = async (file) => {
  const formData = new FormData()
  formData.append('file', file)
  const token = localStorage.getItem('token')
  const res = await axios.post('/api/upload', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
      ...(token ? { Authorization: `Bearer ${token}` } : {})
    }
  })
  return res.data
}

export const getStats = () => api.get('/admin/stats')
export const getAllDishes = (params) => api.get('/admin/dishes', { params })
export const createDish = (data) => api.post('/admin/dishes', data)
export const updateDish = (id, data) => api.put(`/admin/dishes/${id}`, data)
export const deleteDish = (id) => api.delete(`/admin/dishes/${id}`)

export const getAdminCategories = () => api.get('/admin/categories')
export const createCategory = (data) => api.post('/admin/categories', data)
export const updateCategory = (id, data) => api.put(`/admin/categories/${id}`, data)
export const deleteCategory = (id) => api.delete(`/admin/categories/${id}`)

export const getAdminOrders = (params) => api.get('/admin/orders', { params })
export const updateOrderStatus = (id, data) => api.put(`/admin/orders/${id}/status`, data)
