<template>
<div>
  <header>
    <h1>Admin Dashboard</h1>
    <h2>Welcome to Admin Dashboard</h2>
    <button @click="logout">Logout</button>
  </header>
  <nav>
    <button @click="activeTab='students'">Students</button>
    <button @click="activeTab='companies'">Companies</button>
    <button @click="activeTab='drives'">Placement Drives</button>
    <button @click="activeTab='reports'">Reports</button>
  </nav>
  <main>
    <AdminStudents v-if="activeTab=='students'"></AdminStudents>
    <AdminCompanies v-if="activeTab=='companies'"></AdminCompanies>
    <AdminDrives v-if="activeTab=='drives'"></AdminDrives>
    <AdminReports v-if="activeTab=='reports'"></AdminReports>
  </main>
</div>
</template>

<script>
import AdminCompanies from './AdminCompanies.vue';
import AdminDrives from './AdminDrives.vue';
import AdminReports from './AdminReports.vue';
import AdminStudents from './AdminStudents.vue';

    export default{
        name:'AdminDashboard',
        components:{
          AdminCompanies,
          AdminDrives,
          AdminReports,
          AdminStudents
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
