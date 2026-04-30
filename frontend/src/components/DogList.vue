<template>
  <div class="dog-container">
    <div class="search-box">
      <input 
        v-model="searchQuery" 
        @input="searchBreeds"
        type="text" 
        placeholder="🔍 Buscar raza de perro..."
      />
    </div>
    
    <div v-if="loading" class="loading">Cargando...</div>
    
    <div v-else class="dogs-grid">
      <template v-for="dog in dogs" :key="dog.id">
        <!-- Card horizontal expandida (cuando hay una seleccionada) -->
        <div v-if="expandedCardId === dog.id" class="dog-card-horizontal-full">
          <button class="btn-cerrar" @click="toggleCard(dog.id)">✕ Cerrar</button>
          <div class="card-content">
            <div class="card-image-container">
              <img v-if="dog.image?.url" :src="dog.image.url" :alt="dog.name" class="full-image" />
            </div>
            <div class="card-info">
              <div class="header">
                <h2>{{ dog.name }}</h2>
                <span>Ficha Completa</span>
              </div>
              <div class="details-grid">
                <div class="detail-item">
                  <strong>📏 Altura:</strong>
                  <p>Imperial: {{ dog.height?.imperial }} in / Metric: {{ dog.height?.metric }} cm</p>
                </div>
                <div class="detail-item">
                  <strong>⚖️ Peso:</strong>
                  <p>Imperial: {{ dog.weight?.imperial }} lbs / Metric: {{ dog.weight?.metric }} kg</p>
                </div>
                <div class="detail-item">
                  <strong>⭐️ Temperamento:</strong>
                  <p>{{ dog.temperament || 'No disponible' }}</p>
                </div>
                <div class="detail-item">
                  <strong>📅 Esperanza de Vida:</strong>
                  <p>{{ dog.life_span || 'N/A' }}</p>
                </div>
                <div class="detail-item">
                  <strong>🇩🇪 Origen:</strong>
                  <p>{{ dog.origin || dog.country_code || 'Desconocido' }}</p>
                </div>
                <div class="detail-item">
                  <strong>📦 Breed Group:</strong>
                  <p>{{ dog.breed_group || 'N/A' }}</p>
                </div>
              </div>
              <div class="extra-info">
                <p><strong>📍 Historia:</strong> {{ dog.history || 'No hay datos históricos disponibles.' }}</p>
                <p><strong>ℹ️ Descripción:</strong> {{ dog.description || 'Pequeña raza con gran personalidad...' }}</p>
              </div>
            </div>
          </div>
        </div>

        <!-- Card vertical normal (solo visible cuando no hay ninguna expandida) -->
        <div v-else class="dog-card">
          <img 
            v-if="dog.image?.url" 
            :src="dog.image.url" 
            :alt="dog.name"
            class="dog-image"
          />
          <div v-else class="dog-image-placeholder">🐕</div>
          <h3>{{ dog.name }}</h3>
          <p><strong>Temperamento:</strong> {{ dog.temperament || 'No disponible' }}</p>
          <p><strong>Origen:</strong> {{ dog.origin || 'Desconocido' }}</p>
          <p><strong>Vida útil:</strong> {{ dog.life_span || 'N/A' }} años</p>
          <p><strong>Peso:</strong> {{ dog.weight?.metric || 'N/A' }} kg</p>
          
          <button 
            class="btn-ver-mas" 
            @click="toggleCard(dog.id)"
          >
            Ver más información
          </button>
        </div>
      </template>
    </div>
    
    <div v-if="!searchQuery && allDogs.length > visibleCount" class="load-more-container">
      <button class="btn-cargar-mas" @click="loadMore">
        Cargar más ({{ allDogs.length - visibleCount }} restantes)
      </button>
    </div>
    
    <div v-if="error" class="error">{{ error }}</div>
  </div>
</template>

<script>
import api from '../services/api.js'

export default {
  name: 'DogList',
  data() {
    return {
      dogs: [],
      allDogs: [],
      visibleCount: 9,
      searchQuery: '',
      loading: false,
      error: null,
      expandedCardId: null
    }
  },
  async mounted() {
    await this.fetchAllBreeds()
  },
  methods: {
    toggleCard(dogId) {
      this.expandedCardId = this.expandedCardId === dogId ? null : dogId
    },
    async fetchAllBreeds() {
      this.loading = true
      this.error = null
      try {
        const data = await api.getAllBreeds()
        this.allDogs = data
        this.dogs = data.slice(0, this.visibleCount)
      } catch (err) {
        this.error = 'Error al cargar las razas de perros'
        console.error(err)
      } finally {
        this.loading = false
      }
    },
    loadMore() {
      this.visibleCount += 9
      this.dogs = this.allDogs.slice(0, this.visibleCount)
    },
    async searchBreeds() {
      if (!this.searchQuery.trim()) {
        await this.fetchAllBreeds()
        return
      }
      
      this.loading = true
      this.error = null
      try {
        const data = await api.searchBreeds(this.searchQuery)
        this.dogs = data
      } catch (err) {
        this.error = 'Error al buscar razas'
        console.error(err)
      } finally {
        this.loading = false
      }
    }
  }
}
</script>

<style scoped>
.dog-container {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
}

.search-box input {
  width: 70%;
  padding: 12px;
  font-size: 16px;
  border: 4px solid var(#0B1957);
  border-radius: 50px;
  margin-bottom: 40px;
}

.search-box input:focus {
  outline: none;
  border-color: var(#0B1957);
}

.loading {
  text-align: center;
  padding: 40px;
  font-size: 18px;
}

.error {
  color: red;
  text-align: center;
  padding: 20px;
}

/* ==================== BASE STYLES ==================== */
.dogs-grid {
  display: grid;
  grid-template-columns:repeat(3, 1fr);
  gap: 20px;
}

.dog-card {
  border: 3px solid var(--border);
  border-radius: 12px;
  padding: 16px;
  transition: transform 0.5s, box-shadow 0.5s;
  background-color: #f1e4d7;
  overflow:hidden;
}
.dog-card:hover { transform: translateY(-4px); box-shadow: var(--shadow); }

.dog-image, .dog-image-placeholder {
  width: 100%;
  height: 300px;
  border-radius: 8px;
  margin-bottom: 12px;
}
.dog-image-placeholder {
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 60px;
  background: #ddd;
}

.dog-card h3 { margin: 0 0 12px; color: var(--text-h); }
.dog-card p { margin: 6px 0; font-size: 14px; color: var(--text); }

.btn-ver-mas {
  margin-top: 12px;
  padding: 10px 20px;
  background: #3d3d3d;
  color: #F8F3EA;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 600;
  width: 100%;
}
.btn-ver-mas:hover { background: #222; transform: scale(1.02); }

/* ==================== HORIZONTAL CARDS ==================== */
.dog-card-horizontal, .dog-card-horizontal-full {
  background: #f1e4d7;
  border-radius: 15px;
  overflow: hidden;
  box-shadow: 0 4px 15px rgba(0,0,0,0.1);
}

.dog-card-horizontal-full {
  grid-column: 1 / -1;
  border-radius: 20px;
  box-shadow: 0 8px 30px rgba(0,0,0,0.15);
  animation: expandFull 0.4s ease-out;
  position: relative;
}
@keyframes expandFull { from { opacity: 0; transform: scale(0.95); } to { opacity: 1; transform: scale(1); } }

.dog-card-horizontal-full .card-content { display: flex; min-height: 400px; }
.dog-card-horizontal-full .btn-cerrar {
  position: absolute;
  top: 15px; right: 15px;
  background: #3d3d3d;
  color: #F8F3EA;
  border: none;
  padding: 8px 16px;
  border-radius: 20px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 600;
  z-index: 10;
}
.btn-cerrar:hover { background: #222; transform: scale(1.05); }

/* ==================== CARD LAYOUT ==================== */
.card-image-container { flex: 0 0 45%; min-width: 150px; height: 100%; }
.full-image { width: 100%; height: 100%; object-fit: cover; }

.card-info {
  flex: 3;
  padding: 15px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  overflow-y: auto;
}
.card-info h2 { font-size: 1.2rem; margin: 0; color: #1a1a1a; }

.details-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 8px;
  border-top: 1px solid #dcd0c0;
  border-bottom: 1px solid #dcd0c0;
  padding: 10px 0;
}

.detail-item {
  background: rgba(255, 255, 255, 0.3);
  padding: 8px;
  border-radius: 6px;
}
.detail-item strong { display: block; font-size: 0.75rem; color: #333; }
.detail-item p { font-size: 0.7rem; margin: 3px 0 0; }
.extra-info p { font-size: 0.75rem; line-height: 1.3; margin-bottom: 8px; }

/* ==================== MEDIA QUERIES ==================== */
@media (max-width: 1024px) {
  .dogs-grid { grid-template-columns: repeat(3, 1fr); }
  .dog-card-horizontal-full .card-image-container { flex: 0 0 45%; min-width: 250px; }
  .dog-card-horizontal-full .details-grid { grid-template-columns: repeat(2, 1fr); }
}

@media (max-width: 768px) {
  .dogs-grid { grid-template-columns: repeat(2, 1fr); }
  .dog-card { padding: 12px; }
  .dog-card h3 { font-size: 1.1rem; }
  .dog-card p, .search-box input { font-size: 14px; padding: 10px; }
  
  .dog-card-horizontal-full {
    position: fixed;
    inset: 0;
    z-index: 1000;
    border-radius: 0;
    display: flex;
    flex-direction: column;
  }
  .dog-card-horizontal-full .card-content { flex-direction: column; flex: 1; overflow-y: auto; }
  .dog-card-horizontal-full .card-image-container { flex: none; width: 100%; height: 250px; }
  .dog-card-horizontal-full .card-info { padding: 20px; flex: 1; }
  .dog-card-horizontal-full .card-info h2 { font-size: 1.5rem; }
  .dog-card-horizontal-full .details-grid { grid-template-columns: 1fr 1fr; }
}

@media (max-width: 480px) {
  .dogs-grid { grid-template-columns: 1fr; gap: 15px; }
  .dog-image { height: 150px; }
  .btn-ver-mas { padding: 8px 16px; font-size: 12px; }
  .dog-card-horizontal-full .card-image-container { height: 200px; }
  .dog-card-horizontal-full .details-grid { grid-template-columns: 1fr; }
  .dog-card-horizontal-full .card-info h2 { font-size: 1.3rem; }
}

/* Modal overlay */
.dog-card-horizontal-full::before {
  content: '';
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.5);
  z-index: -1;
}
@media (min-width: 769px) { .dog-card-horizontal-full::before { display: none; } }

.load-more-container {
  text-align: center;
  margin-top: 30px;
  margin-bottom: 20px;
}

.btn-cargar-mas {
  padding: 14px 40px;
  background: linear-gradient(135deg, #3d3d3d 0%, #5a5a5a 100%);
  color: #F8F3EA;
  border: none;
  border-radius: 30px;
  cursor: pointer;
  font-size: 16px;
  font-weight: 600;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(0,0,0,0.2);
}

.btn-cargar-mas:hover {
  background: linear-gradient(135deg, #222 0%, #444 100%);
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(0,0,0,0.3);
}

.btn-cargar-mas:active {
  transform: translateY(0);
}
</style>