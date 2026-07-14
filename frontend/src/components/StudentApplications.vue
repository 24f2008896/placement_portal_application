<template>
  <div>
    <div v-if="errorMessage">{{ errorMessage }}</div>
    <button @click="export_data">Export Application Data</button>
    <table>
          <thead>
            <th>Application ID</th>
            <th>Company Name</th>
            <th>Position</th>
            <th>Application Date</th>
            <th>Application Status</th>
            <th>Application Feedback</th>
          </thead>
      <tbody>
      <tr v-for="appl in data" :key="appl.application_id">
        <td>{{ appl.application_id }}</td>
        <td>{{ appl.company_name }}</td>
        <td>{{ appl.position }}</td>
        <td>{{ appl.application_date }}</td>
        <td>{{ appl.application_status }}</td>
        <td>{{ appl.feedback }}</td>
      </tr>
      <tr v-if="data.length===0">
        <td colspan="6" style="text-align: center; color: #888; padding: 15px;">No Placement Drives found</td>
      </tr>
      </tbody>
    </table>
  </div>
</template>

<script>
import axios from 'axios';
export default{
  name: 'StudentApplications',
  data(){
    return{
      data:[],
      errorMessage:''
    }
  },
  mounted(){
    this.getApplications()
  },
  methods:{
    async getApplications(){
      try{
        const token = localStorage.getItem('access_token')
        const resp = await axios.get('http://127.0.0.1:5000/api/student/get/applications',{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.data= resp.data
      }catch(error){
        console.log(error)
      }
    },
    async export_data(){
      try{
        const token = localStorage.getItem('access_token')
        await axios.post('http://127.0.0.1:5000/api/student/export/application',{},{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        alert('Check your email')
      }catch(error){
        this.errorMessage = error.response?.data?.message
        console.log(error)
      }
    }
  }
}
</script>

<style scoped>
div {
  background-color: var(--bg-surface);
  padding: 1.5rem;
  border-radius: 0.5rem;
}

button {
  background-color: var(--color-accent);
  color: var(--bg-surface);
  border: none;
  padding: 0.65rem 1.25rem;
  font-size: 0.9rem;
  font-weight: 600;
  border-radius: 0.375rem;
  cursor: pointer;
  transition: background-color 0.15s ease;
  margin-bottom: 1.25rem;
}

button:hover {
  background-color: var(--color-accent-hover);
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

th, td {
  padding: 0.85rem 1rem;
  font-size: 0.9rem;
  text-align: left;
  vertical-align: middle;
}

th {
  background-color: var(--color-secondary);
  color: var(--bg-surface);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

td {
  color: var(--text-primary);
  border-bottom: 1px solid var(--border-color);
}

tr:last-child td {
  border-bottom: none;
}

tr:hover td {
  background-color: var(--bg-dominant);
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
