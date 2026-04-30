<script setup>
import { ref } from 'vue'
import viteLogo from '../assets/vite.svg'
import heroImg from '../assets/hero.png'
import vueLogo from '../assets/vue.svg'

const count = ref(0)
</script>

<template>
  <section id="center">
    <h1>Bienvenido a Dog Web.co</h1>
    <p>🐾 Dog Web
      Tu ventana al mundo canino

      Dog Web es una plataforma digital minimalista y eficiente diseñada para explorar el fascinante universo de las razas de perros. Nuestra misión es centralizar la información técnica y emocional de cada raza en un solo lugar, ofreciendo una experiencia visual intuitiva y rápida.

      ¿Qué puedes hacer en Dog Web?

          🔍 Búsqueda Inteligente: Encuentra cualquier raza al instante con nuestro motor de búsqueda en tiempo real.

          📊 Fichas Técnicas: Consulta datos precisos sobre peso, altura y esperanza de vida.

          🧠 Perfiles de Temperamento: Descubre la personalidad de cada perro (si es ideal para familias, activo o tranquilo).

          🌍 Historia y Origen: Conoce las raíces geográficas de cada canino.</p>
    
    <!-- <div>
      
      <p>Contactanos <code>https://api.thedogapi.com/v1</code> </p>
    </div> -->
    <!-- <button type="button" class="counter" @click="count++">
      Count is {{ count }}
    </button> -->
  </section>

  <div class="ticks"></div>

  <section id="next-steps">
    <div id="docs">
      <svg class="icon" role="presentation" aria-hidden="true">
        <use href="/icons.svg#documentation-icon"></use>
      </svg>
      <h2>Documentation</h2>
      <p>Documentacion texto de relleno</p>
      <ul>
        <li>
          <a href="https://vite.dev/" target="_blank">
            <img class="logo" :src="viteLogo" alt="" />
            Explore Vite
          </a>
        </li>
        <li>
          <a href="https://vuejs.org/" target="_blank">
            <img class="button-icon" :src="vueLogo" alt="" />
            Learn more
          </a>
        </li>
      </ul>
    </div>
    <div id="social">
      <svg class="icon" role="presentation" aria-hidden="true">
        <use href="/icons.svg#social-icon"></use>
      </svg>
      <h2>Contactanos </h2>
      <p>Estamos aquí para ayudarte</p>
      <ul>
        <li>
          <a href="https://github.com/vitejs/vite" target="_blank">
            <svg class="button-icon" role="presentation" aria-hidden="true">
              <use href="/icons.svg#github-icon"></use>
            </svg>
            GitHub
          </a>
        </li>
        <li>
          <a href="https://chat.vite.dev/" target="_blank">
            <svg class="button-icon" role="presentation" aria-hidden="true">
              <use href="/icons.svg#discord-icon"></use>
            </svg>
            Discord
          </a>
        </li>
        <li>
          <a href="https://x.com/vite_js" target="_blank">
            <svg class="button-icon" role="presentation" aria-hidden="true">
              <use href="/icons.svg#x-icon"></use>
            </svg>
            X.com
          </a>
        </li>
        <li>
          <a href="https://bsky.app/profile/vite.dev" target="_blank">
            <svg class="button-icon" role="presentation" aria-hidden="true">
              <use href="/icons.svg#bluesky-icon"></use>
            </svg>
            Bluesky
          </a>
        </li>
      </ul>
    </div>
  </section>

  <div class="ticks"></div>
  <section id="spacer"></section>
</template>
