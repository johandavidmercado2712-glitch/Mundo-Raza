<template>
  <footer class="footer">
    <div class="footer-content">
      <div class="footer-links">
        <a href="#">Facebook</a>
        <a href="#">Twitter</a>
        <a href="#">Google+</a>
        <a href="#">LinkedIn</a>
        <a href="#">Instagram</a>
      </div>
      <div class="footer-text">
        <p>Bienvenido al mundo de las mascotas. Encuentra la raza perfecta para ti y tu familia.</p>
      </div>
      <div class="footer-copyright">
        &copy; 2026 — <strong>Mundo Raza</strong>
      </div>
    </div>
  </footer>
</template>

<script>
export default {
  name: 'Footer'
}
</script>

<style scoped>
.footer {
  background-color: #3d3d3d;
  color: #F8F3EA;
  padding: 30px 20px;
  margin-top: 40px;
}

.footer-content {
  max-width: 1200px;
  margin: 0 auto;
  text-align: center;
}

.footer-links {
  display: flex;
  justify-content: center;
  gap: 20px;
  margin-bottom: 20px;
}

.footer-links a {
  color: #F8F3EA;
  text-decoration: none;
  font-size: 14px;
  transition: color 0.3s ease;
}

.footer-links a:hover {
  color: #aa3bff;
}

.footer-text {
  margin-bottom: 15px;
}

.footer-text p {
  font-size: 14px;
  line-height: 1.5;
  color: #ccc;
}

.footer-copyright {
  font-size: 12px;
  color: #999;
}

.footer-copyright strong {
  color: #F8F3EA;
}

@media (max-width: 768px) {
  .footer-links {
    flex-wrap: wrap;
    gap: 15px;
  }
}
</style>