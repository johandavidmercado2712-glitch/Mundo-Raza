<template>
  <router-view></router-view>
</template>

<script>

import DogList from './src/components/DogList.vue';
import HelloWorld from './src/components/HelloWorld.vue';
import Encabezado from './src/components/Encabezado.vue';

export default {
  name: 'App',
  components: {
    DogList,
    HelloWorld,
    Encabezado
  }

}
</script>