import api from './index'

export const getCategories = () => api.get('/categories')
export const getDishes = (params) => api.get('/dishes', { params })
export const getDishDetail = (id) => api.get(`/dishes/${id}`)
export const getFilterOptions = () => api.get('/filter-options')
