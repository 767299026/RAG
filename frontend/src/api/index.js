import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 30000,
})

// 请求拦截器
api.interceptors.request.use(config => {
  console.log(`[API] ${config.method?.toUpperCase()} ${config.url}`)
  return config
})

// 响应拦截器
api.interceptors.response.use(
  response => response.data,
  error => {
    console.error('[API Error]', error.response?.data || error.message)
    return Promise.reject(error)
  }
)

/**
 * 上传文档
 * @param {File} file
 * @returns {Promise}
 */
export function uploadDocument(file) {
  const formData = new FormData()
  formData.append('file', file)
  return api.post('/upload', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  })
}

/**
 * 提问
 * @param {string} question
 * @returns {Promise}
 */
export function askQuestion(question) {
  return api.post('/ask', { question })
}

/**
 * 获取文档列表
 * @returns {Promise}
 */
export function getDocuments() {
  return api.get('/documents')
}

/**
 * 获取集合信息
 * @returns {Promise}
 */
export function getCollectionInfo() {
  return api.get('/collection/info')
}

export default api
