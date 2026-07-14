<script setup>
import { RouterLink, RouterView } from 'vue-router'

</script>

<template>
  <header>

    <div class="wrapper">
      Placement Management Portal

      <nav>
        <RouterLink to="/">Home</RouterLink>
        <RouterLink to="/admin">Admin Login</RouterLink>
        <RouterLink to="/company">Find your next HIRE</RouterLink>
        <RouterLink to="/student">Land your next JOB</RouterLink>
      </nav>
    </div>
  </header>

  <RouterView />
</template>

<style scoped>
header {
  line-height: 1.5;
  background-color: var(--bg-surface);
  border-bottom: 1px solid var(--border-color);
  padding: 1rem 2rem;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.02);
}

.logo {
  display: block;
  margin: 0 auto 1.5rem;
  border-radius: 0.5rem;
  object-fit: cover;
}

header .wrapper {
  width: 100%;
}

nav {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  width: 100%;
  text-align: center;
}

nav a {
  display: block;
  padding: 0.75rem 1rem;
  color: var(--text-muted);
  font-weight: 500;
  text-decoration: none;
  border-radius: 0.375rem;
  transition: all 0.2s ease;
}

nav a:hover {
  background-color: var(--bg-dominant);
  color: var(--color-secondary);
}

nav a.router-link-active {
  background-color: var(--color-secondary);
  color: var(--bg-surface);
  font-weight: 600;
}

nav a[to="/company"],
nav a[to="/student"] {
  border: 1px solid var(--color-accent);
  color: var(--color-accent);
}

nav a[to="/company"]:hover,
nav a[to="/student"]:hover {
  background-color: var(--color-accent);
  color: var(--bg-surface);
}

nav a[to="/company"].router-link-active,
nav a[to="/student"].router-link-active {
  background-color: var(--color-accent);
  border-color: var(--color-accent);
  color: var(--bg-surface);
}

@media (min-width: 1024px) {
  header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 1rem 4rem;
    max-height: 80px;
  }

  .logo {
    margin: 0;
  }

  header .wrapper {
    display: flex;
    justify-content: flex-end;
    align-items: center;
  }

  nav {
    display: flex;
    flex-direction: row;
    align-items: center;
    gap: 1rem;
    width: auto;
    margin: 0;
    padding: 0;
  }

  nav a {
    display: inline-block;
  }
}
</style>

