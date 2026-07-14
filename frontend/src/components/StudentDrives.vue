<template>
  <div>
    <div v-if="errorMessage">{{ errorMessage }}</div>
    <input type="text" placeholder="Search by Company Name, Job Position or Skills" v-model="search_query" @keyup.enter="handleSearch">
    <button @click="handleSearch">Search</button>
    <button @click="clearSearch" v-if="isSearched" style="margin-left: 5px;">Clear</button>
    <table>
          <thead>
            <th>Drive ID</th>
            <th>Company ID</th>
            <th>Job Title</th>
            <th>Job Description</th>
            <th>Job Location</th>
            <th>Branch / Department</th>
            <th>Salary</th>
            <th>Skills Required</th>
            <th>Required CGPA(0.0 if no restrictions on cgpa)</th>
            <th>Required Year of Graduation</th>
            <th>Application Deadline</th>
            <th>Drive Status</th>
            <th>Actions</th>
          </thead>
      <tbody>
      <tr v-for="drive in data" :key="drive.drive_id">
        <td>{{ drive.drive_id }}</td>
        <td>{{ drive.company }}</td>
        <td>{{ drive.job_title }}</td>
        <td>{{ drive.job_description }}</td>
        <td>{{ drive.job_location }}</td>
        <td>{{ drive.branch }}</td>
        <td>{{ drive.salary }}</td>
        <td>{{ drive.required_skills }}</td>
        <td>{{ drive.required_cgpa }}</td>
        <td>{{ drive.required_graduation_year }}</td>
        <td>{{ drive.application_deadline }}</td>
        <td>{{ drive.drive_status }}</td>
        <td><button @click="apply(drive.drive_id)">Apply</button></td>
      </tr>
      <tr v-if="data.length===0">
        <td colspan="13" style="text-align: center; color: #888; padding: 15px;">No Placement Drives found</td>
      </tr>
    </tbody>
    </table>
  </div>
</template>

<script>
import axios from 'axios';
import { jwtDecode } from 'jwt-decode';

export default{
  name:'StudentDrives',
  data(){
    return{
      data:[],
      isSearched:false,
      search_query:'',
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
        const resp = await axios.get('http://127.0.0.1:5000/api/student/get/drives',{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.data = resp.data
      }catch(error){

        console.log(error)
      }
    },
    async handleSearch() {
      if (!this.search_query.trim()) {
        this.clearSearch();
        return;
      }

      try {
        const token = localStorage.getItem('access_token');

        const resp = await axios.get(`http://127.0.0.1:5000/api/student/search/drive/${this.search_query}`, {
          headers: {
            Authorization: `Bearer ${token}`
          }
        });
        this.data= resp.data;
        this.isSearched = true;
      } catch (error) {
        console.log(error);
      }
    },
    clearSearch(){
      this.search_query=''
      this.isSearched=false
      this.getDrives()
    },
    async apply(d_id){
      try{
        const token = localStorage.getItem('access_token')
        const email = jwtDecode(token).sub
        await axios.post(`http://127.0.0.1:5000/api/student/apply/${d_id}/${email}`,{},{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.$router.go(0)
      }catch(error){
        this.errorMessage = error.response?.data?.message
        console.log(error)
      }
    }
  }
}
</script>

<style scoped>
/* 60% Dominant: Content Canvas and Inputs */
div {
  background-color: var(--bg-surface);
  padding: 1rem;
  border-radius: 0.5rem;
  overflow-x: auto;
}

input[type="text"] {
  padding: 0.5rem 0.75rem;
  font-size: 0.9rem;
  border: 1px solid var(--border-color);
  border-radius: 0.375rem;
  background-color: var(--bg-dominant);
  color: var(--text-primary);
  min-width: 360px;
  margin-right: 0.5rem;
}

input[type="text"]:focus {
  outline: none;
  border-color: var(--color-secondary);
  background-color: var(--bg-surface);
}

table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  margin-top: 1.25rem;
  background-color: var(--bg-surface);
  border: 1px solid var(--border-color);
  border-radius: 0.375rem;
  overflow: hidden;
}

td {
  padding: 0.75rem 1rem;
  color: var(--text-primary);
  border-bottom: 1px solid var(--border-color);
  font-size: 0.85rem;
  vertical-align: middle;
}

tr:last-child td {
  border-bottom: none;
}

tr:hover td {
  background-color: var(--bg-dominant);
}

/* 30% Secondary: Headers and Structural Identification */
th {
  background-color: var(--color-secondary);
  color: var(--bg-surface);
  font-weight: 600;
  text-align: left;
  padding: 0.85rem 1rem;
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

/* 10% Accent: Action Controls and Alerts */
button {
  padding: 0.5rem 1rem;
  font-size: 0.85rem;
  font-weight: 600;
  border-radius: 0.375rem;
  border: none;
  cursor: pointer;
  background-color: var(--color-accent);
  color: var(--bg-surface);
  transition: background-color 0.15s ease;
}

button:hover {
  background-color: var(--color-accent-hover);
}

button:nth-of-type(2) {
  background-color: transparent;
  color: var(--text-muted);
  border: 1px solid var(--border-color);
}

button:nth-of-type(2):hover {
  background-color: var(--bg-dominant);
  color: var(--text-primary);
}

td button {
  padding: 0.4rem 0.75rem;
  font-size: 0.8rem;
  margin-right: 0.35rem;
}

td button:nth-of-type(1) {
  background-color: #16a34a; /* Direct Approve Accent */
}

td button:nth-of-type(1):hover {
  background-color: #15803d;
}

td button:has(+ button),
td button:last-child {
  background-color: var(--color-danger); /* Reject / Blacklist Accent */
}

td button:has(+ button):hover,
td button:last-child:hover {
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
