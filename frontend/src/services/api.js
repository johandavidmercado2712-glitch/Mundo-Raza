import axios from 'axios'

const API_URL = 'http://localhost:5000'

export default {
  async getAllBreeds() {
    const response = await axios.get(`${API_URL}/dogs/breeds`)
    return response.data
  },

  async searchBreeds(query) {
    const response = await axios.get(`${API_URL}/dogs/breeds`, { params: { raza: query } })
    return response.data
  },

  async getBreedById(id) {
    const response = await axios.get(`${API_URL}/dogs/breeds/${id}`)
    return response.data
  },

  async getImage(imageId) {
    const response = await axios.get(`${API_URL}/images/${imageId}`)
    return response.data
  }
}