import api from './index'

export const getProfile = () => api.get('/user/profile')
export const updateProfile = (data) => api.put('/user/profile', data)
export const getMyOrders = (params) => api.get('/user/orders', { params })
