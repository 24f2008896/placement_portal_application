<template>
  <div>
      <div v-if="errorMessage">{{ errorMessage }}</div>
    <table>
          <thead>
            <th>Application ID</th>
            <th>Student Name</th>
            <th>Company Name</th>
            <th>Job Position</th>
            <th>Application Date</th>
            <th>Application Status</th>
            <th>Application Feedback</th>
          </thead>
      <tbody>
      <tr v-for="appl in data" :key="appl.application_id">
        <td>{{ appl.application_id }}</td>
        <td>{{ appl.student_name }}</td>
        <td>{{ appl.company_name }}</td>
        <td>{{ appl.position }}</td>
        <td>{{ appl.application_date }}</td>
        <td>{{ appl.application_status }}</td>
        <td>{{ appl.feedback }}</td>
      </tr>
      <tr v-if="data.length===0">
        <td colspan="7" style="text-align: center; color: #888; padding: 15px;">No Applications found</td>
      </tr>
    </tbody>
    </table>
  </div>
</template>

<script>
import axios from 'axios';

export default{
  name:'AdminApplications',
  data(){
    return{
      data:[],
      errorMessage:''
    }
  },
  mounted(){
    this.getDrives()
  },
  methods:{
    async getDrives(){
      try{
        const token = localStorage.getItem('access_token')
        const resp = await axios.get('http://127.0.0.1:5000/api/admin/applications/get',{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.data = resp.data
      }catch(error){
        this.errorMessage = error.response?.data?.message
        console.log(error)
      }
    }
  }
}
</script>

<style scoped>
/* 60% Dominant: Content Area and Canvas */
div {
  background-color: var(--bg-surface);
  padding: 1rem;
  border-radius: 0.5rem;
}

table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  background-color: var(--bg-surface);
  border: 1px solid var(--border-color);
  border-radius: 0.375rem;
  overflow: hidden;
}

td {
  padding: 0.85rem 1rem;
  color: var(--text-primary);
  border-bottom: 1px solid var(--border-color);
  font-size: 0.9rem;
}

tr:last-child td {
  border-bottom: none;
}

tr:hover td {
  background-color: var(--bg-dominant);
}

/* 30% Secondary: Headers and Structural Branding */
th {
  background-color: var(--color-secondary);
  color: var(--bg-surface);
  font-weight: 600;
  text-align: left;
  padding: 1rem;
  font-size: 0.85rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

/* 10% Accent: High-Contrast Dynamic Feedback Notifications */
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
