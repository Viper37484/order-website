import api from './index'

export const sendChat = (data) => api.post('/chat', data)
export const getChatHistory = () => api.get('/chat/history')
export const clearChatHistory = () => api.delete('/chat/history')
