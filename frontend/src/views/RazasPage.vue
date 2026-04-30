<template>
  <EncabezadoRaza/>
  <div id="app2">
    <h1>Buscador De Razas</h1>
    <p>Bienvenido al mundo de las razas de las mascotas</p>
    <DogList/>
  </div>
  <Footer/>
</template>

<script>
import DogList from '../components/DogList.vue';
import EncabezadoRaza from '../components/EncabezadoRaza.vue';
import Footer from '../components/Footer.vue';
export default {
  name: 'RazasPage',
  components: {
    DogList,
    EncabezadoRaza,
    Footer
  }
}
</script>