<template>
  <header class="header-container">
    <div class="top-row">
      <div class="logo-box">
        <div class="logo-content">
          <div class="logo-icon">
              <img src="../assets/logo.png" alt="Logo" />
          </div>
          
          <span class="logo-subtext"></span>
        </div>
      </div>

      <div class="hero-box">
        <div class="hero-overlay">
          <div class="glass-card">
            <h2>🐶​¿Sabías que cada raza tiene necesidades únicas? Aquí te ayudamos a entender su comportamiento, cuidado y salud para que crezcan felice</h2>
            <p>Tu guía definitiva para encontrar a tu mejor amigo. Explora cientos de razas y descubre cuál se adapta mejor a tu estilo de vida. </p>
          </div>
        </div>
      </div>
    </div>
    <h1 class="logo-text">Mundo Raza</h1>
    <nav class="nav-bar">
      <div class="nav-links">
        <router-link to="/">Volver Al Inicio</router-link>
        <a href="#">Filtrar Razas</a>
        <a href="#">Cuidar Razas</a>
      </div>
      <div class="nav-actions">
        <button class="btn-outline">🐕</button>
        <button class="btn-outline">🐩</button>
        <button class="btn-primary">🐕‍🦺</button>
      </div>
    </nav>
  </header>
</template>

<style scoped>
/* Contenedor Principal */
.header-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
  padding: 24px;
  font-family: 'Inter', system-ui, -apple-system, sans-serif;
  max-width: 1250px;
  margin: 0 auto;
  background-color: #F8F3EA; /* Color Base Crema */
  border-radius: 20px;
}

/* Fila Superior: Logo y Hero */
.top-row {
  display: flex;
  gap: 30px;
  height: 220px;
  width: 1000px;
  margin-top:20px;
}

.logo-box {
  flex: 1;
  background-color: #E6D8C7; /* Color Arena */
  border-radius: 18px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 1px solid rgba(0, 0, 0, 0.05);
  border-radius: 280px;
}
.logo-icon img {
  width: 200px;
  height: 200px;
  margin: 20px;
  border-radius: 50%;
}

.logo-content {
  text-align: center;
}

.logo-text {
  margin: 0;
  font-size: 1.8rem;
  letter-spacing: -1px;
  color: #3d3d3d;
  font-weight: 700;
  text-align: start;
}

.logo-subtext {
  font-size: 0.75rem;
  letter-spacing: 4px;
  color: #6b6b6b;
  display: block;
}

/* Banner Principal */
.hero-box {
  flex: 3;
  background-image: url('https://images.unsplash.com/photo-1449156001437-3a1621dfbe69?auto=format&fit=crop&q=80&w=1200');
  background-size: cover;
  background-position: center;
  border-radius: 18px;
  position: relative;
  overflow: hidden;
}

.hero-overlay {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(0, 0, 0, 0.15);
}

/* Efecto Cristal */
.glass-card {
  background: rgba(248, 243, 234, 0.85); /* Crema con transparencia */
  backdrop-filter: blur(8px);
  padding: 35px 55px;
  border-radius: 15px;
  text-align: center;
  border: 1px solid rgba(230, 216, 199, 0.5);
  color: #2c2c2c;
}

/* Navegación Inferior */
.nav-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 5px;
}

.nav-links {
  display: flex;
  gap: 30px;
}

.nav-links a {
  text-decoration: none;
  color: #4a4a4a;
  font-weight: 700;
  font-size: 0.85rem;
  transition: color 0.3s ease;
}

.nav-links a:hover {
  color: #8b7355;
}

.nav-actions {
  display: flex;
  gap: 15px;
}

/* Botones */
button {
  padding: 12px 22px;
  border-radius: 10px;
  font-weight: 700;
  cursor: pointer;
  font-size: 0.8rem;
  transition: all 0.2s ease;
}

.btn-outline {
  background: #E6D8C7; /* Arena */
  border: 1.5px solid #d4c3af;
  color: #5d5245;
}

.btn-outline:hover {
  background: #dfcfbc;
  transform: translateY(-1px);
}

.btn-primary {
  background: #3d3d3d; /* Oscuro para contraste */
  border: none;
  color: #F8F3EA;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.btn-primary:hover {
  background: #222;
  transform: scale(1.02);
}

/* Responsividad */
@media (max-width: 900px) {
  .top-row {
    flex-direction: column;
    height: auto;
  }
  .logo-box, .hero-box {
    height: 220px;
  }
  .nav-bar {
    flex-direction: column;
    gap: 20px;
  }
}
</style>