<template>
<div>
   <div v-if="errorMessage">{{ errorMessage }}</div>
  <header>
    <h1>Admin Dashboard</h1>
    <h2>Welcome to Admin Dashboard</h2>
    <button @click="logout">Logout</button>
  </header>
  <nav>
    <button @click="activeTab='students'">Students</button>
    <button @click="activeTab='companies'">Companies</button>
    <button @click="activeTab='drives'">Placement Drives</button>
    <button @click="activeTab='applications'">Applications</button>
    <button @click="activeTab='reports'">Reports</button>
  </nav>
  <main>
    <AdminStudents v-if="activeTab=='students'"></AdminStudents>
    <AdminCompanies v-if="activeTab=='companies'"></AdminCompanies>
    <AdminDrives v-if="activeTab=='drives'"></AdminDrives>
    <AdminApplications v-if="activeTab=='applications'"></AdminApplications>
    <AdminReports v-if="activeTab=='reports'"></AdminReports>
  </main>
</div>
</template>

<script>
import AdminApplications from './AdminApplications.vue';
import AdminCompanies from './AdminCompanies.vue';
import AdminDrives from './AdminDrives.vue';
import AdminReports from './AdminReports.vue';
import AdminStudents from './AdminStudents.vue';

    export default{
        name:'AdminDashboard',
        components:{
          AdminCompanies,
          AdminDrives,
          AdminStudents,
          AdminApplications,
          AdminReports
        },
        data(){
          return{
            activeTab:'students',
          }
        },
        methods:{
          logout(){
            localStorage.removeItem('access_token');
            this.$router.push('/')
          }
        }
    }
</script>

<style scoped>
/* 60% Dominant: Core Viewport Layout Space */
div {
  background-color: var(--bg-dominant);
  min-height: 100vh;
  padding: 1.5rem;
}

header {
  background-color: var(--bg-surface);
  padding: 1.25rem 1.5rem;
  border-radius: 0.5rem;
  margin-bottom: 1.25rem;
  border: 1px solid var(--border-color);
  display: flex;
  justify-content: space-between;
  align-items: center;
}

header h2 {
  color: var(--text-muted);
  font-size: 1rem;
  font-weight: 400;
  margin: 0.25rem 0 0 0;
}

main {
  background-color: var(--bg-surface);
  padding: 1.5rem;
  border-radius: 0.5rem;
  border: 1px solid var(--border-color);
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
}

/* 30% Secondary: Global Navigation and Main Branding */
header h1 {
  color: var(--color-secondary);
  font-size: 1.75rem;
  font-weight: 700;
  margin: 0;
}

nav {
  background-color: var(--color-secondary);
  padding: 0.5rem;
  border-radius: 0.5rem;
  margin-bottom: 1.5rem;
  display: flex;
  gap: 0.5rem;
}

nav button {
  background-color: transparent;
  color: rgba(255, 255, 255, 0.75);
  border: none;
  padding: 0.6rem 1.25rem;
  font-size: 0.9rem;
  font-weight: 500;
  border-radius: 0.375rem;
  cursor: pointer;
  transition: all 0.15s ease;
}

nav button:hover {
  background-color: rgba(255, 255, 255, 0.1);
  color: var(--bg-surface);
}

nav button:focus,
nav button.active {
  background-color: var(--bg-surface);
  color: var(--color-secondary);
  font-weight: 600;
}

/* 10% Accent: Callouts and Critical System Actions */
header button {
  background-color: var(--color-danger);
  color: var(--bg-surface);
  border: none;
  padding: 0.5rem 1.25rem;
  font-size: 0.9rem;
  font-weight: 600;
  border-radius: 0.375rem;
  cursor: pointer;
  transition: background-color 0.15s ease;
}

header button:hover {
  background-color: var(--color-danger-hover);
}

div[v-if="errorMessage"] {
  background-color: rgba(220, 38, 38, 0.08);
  border-left: 4px solid var(--color-danger);
  color: var(--color-danger);
  padding: 0.75rem 1rem;
  border-radius: 0.25rem;
  margin-bottom: 1rem;
  font-size: 0.9rem;
  font-weight: 500;
}
</style>
