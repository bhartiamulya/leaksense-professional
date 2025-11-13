import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
})

apiClient.interceptors.request.use(
  (config) => {
    console.log(`Making ${config.method?.toUpperCase()} request to ${config.url}`)
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

apiClient.interceptors.response.use(
  (response) => {
    return response
  },
  (error) => {
    console.error('API Error:', error.response?.data || error.message)
    return Promise.reject(error)
  }
)

export const api = {
  
  healthCheck: () => apiClient.get('/health'),

  
  analyzeImage: (file) => {
    const formData = new FormData()
    formData.append('file', file)
    
    return apiClient.post('/analyze', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    })
  },



  generateReport: (analysisData) => {
    return apiClient.post('/generate-report', analysisData)
  },

  
  getReports: () => {
    return apiClient.get('/reports')
  },

  
  downloadReport: (reportName) => {
    return apiClient.get(`/download-report/${reportName}`, {
      responseType: 'blob'
    })
  },
}

export default apiClient
