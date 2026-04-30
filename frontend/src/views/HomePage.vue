<template>
  <Encabezado/>
  <div id="app">
    <h1>Mundo Raza</h1>
    <p>Bienvenido al mundo de las razas de perros.</p>
    <DogList/>
    <HelloWorld/>
  </div>
  <Footer/>
</template>

<script>
import HelloWorld from '../components/HelloWorld.vue';
import Encabezado from '../components/Encabezado.vue';
import Footer from '../components/Footer.vue';

export default {
  name: 'HomePage',
  components: {
    HelloWorld,
    Encabezado,
    Footer
  }
}
</script>