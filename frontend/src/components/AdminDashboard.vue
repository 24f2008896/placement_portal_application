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

  </nav>
  <main>
    <AdminStudents v-if="activeTab=='students'"></AdminStudents>
    <AdminCompanies v-if="activeTab=='companies'"></AdminCompanies>
    <AdminDrives v-if="activeTab=='drives'"></AdminDrives>
    <AdminApplications v-if="activeTab=='applications'"></AdminApplications>

  </main>
</div>
</template>

<script>
import AdminApplications from './AdminApplications.vue';
import AdminCompanies from './AdminCompanies.vue';
import AdminDrives from './AdminDrives.vue';
import AdminStudents from './AdminStudents.vue';

    export default{
        name:'AdminDashboard',
        components:{
          AdminCompanies,
          AdminDrives,
          AdminStudents,
          AdminApplications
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
