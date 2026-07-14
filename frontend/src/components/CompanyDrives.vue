<template>
  <div>
    <div v-if="errorMessage">{{ errorMessage }}</div>
    <nav>
      <button @click="activeTab='create'">Create Placement Drive</button>
      <button @click="activeTab='view'">View Placement Drives</button>
    </nav>
    <main>
      <div v-if="successMessage">{{ successMessage }}</div>
      <div v-if="errorMessage">{{ errorMessage }}</div>
      <div v-if="activeTab=='create'">
        <h3>You can only create placement drives once you are approved by the admin</h3>
        <form @submit.prevent="create_drive">
          <div>
            <label for="title">Job Title</label>
            <input type="text" id="title" v-model="form.title" required>
          </div>
          <div>
          <label for="descr">Job Description</label>
          <input type="text" id="descr" v-model="form.descr" required>
          </div>
          <div>
            <label for="loc">Job Location</label>
            <input type="text" id="loc" v-model="form.loc" required>
          </div>
          <div>
            <label for="branch">Branch/Department</label>
            <input type="text" id="branch" v-model="form.branch" required>
          </div>
          <div>
            <label for="salary">Salary</label>
            <input type="number" id="salary" v-model="form.salary" required>
          </div>
          <div>
            <label for="skills">Skills Required</label>
            <input type="text" id="skills" v-model="form.skills" required>
          </div>
          <div>
            <label for="cgpa">Required CGPA</label>
            <input type="number" step="0.01" min="0" max="10" id="cgpa" v-model="form.cgpa">
          </div>
          <div>
            <label for="yog">Required Year of Graduation</label>
            <input type="number" id="yog" v-model="form.yog" required>
          </div>
          <div>
            <label for="deadline">Application Deadline</label>
            <input type="date" id="deadline" v-model="form.deadline" required>
          </div>
          <button type="submit">Create Placement Drive</button>
        </form>
      </div>
      <div v-else>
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
      </tr>
      <tr v-if="data.length===0">
        <td colspan="12" style="text-align: center; color: #888; padding: 15px;">No Placement Drives found</td>
      </tr>
      </tbody>
        </table>
      </div>
    </main>
  </div>
</template>

<script>
import axios from 'axios';

export default{
  name:'CompanyDrives',
  data(){
    return {
      activeTab:'view',
      successMessage:'',
      errorMessage:'',
      data:[],
      form:{
        title:'',
        descr:'',
        loc:'',
        branch:'',
        salary:'',
        skills:'',
        cgpa:'',
        yog:'',
        deadline:''
      }
    }
  },
  mounted(){
    this.check_drive()
  },
  methods:{
    async create_drive(){
      try{
        const token = localStorage.getItem('access_token')
        const resp = await axios.post('http://127.0.0.1:5000/api/company/create/drives',this.form,{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.successMessage = resp.data.message
        console.log('Drive creation successful ', resp)
        this.$router.go(0)
      }catch(error){
        this.errorMessage = error.response?.data?.message
      }
    },
    async check_drive(){
      try{
        const token = localStorage.getItem('access_token')
        const resp = await axios.get('http://127.0.0.1:5000/api/company/get/drives',{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.data = resp.data
      }catch(error){
        this.errorMessage = error.response?.data?.message
      }
    }
  }
}
</script>

<style scoped>
div {
  background-color: var(--bg-surface);
  padding: 1rem;
  border-radius: 0.5rem;
}

nav {
  display: flex;
  gap: 0.5rem;
  background-color: var(--color-secondary);
  padding: 0.5rem;
  border-radius: 0.375rem;
  margin-bottom: 1.5rem;
}

nav button {
  background-color: transparent;
  color: rgba(255, 255, 255, 0.75);
  border: none;
  padding: 0.5rem 1.25rem;
  font-size: 0.9rem;
  font-weight: 500;
  border-radius: 0.25rem;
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

main {
  background-color: var(--bg-surface);
}

h3 {
  color: var(--text-muted);
  font-size: 1rem;
  font-weight: 400;
  margin-bottom: 1.5rem;
}

form {
  max-width: 600px;
  display: grid;
  grid-template-columns: 1fr;
  gap: 1rem;
}

form div {
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 0.35rem;
}

form label {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--text-primary);
}

form input[type="text"],
form input[type="number"],
form input[type="date"] {
  padding: 0.6rem 0.75rem;
  font-size: 0.95rem;
  border: 1px solid var(--border-color);
  border-radius: 0.375rem;
  background-color: var(--bg-dominant);
  color: var(--text-primary);
  width: 100%;
  box-sizing: border-box;
}

form input:focus {
  outline: none;
  border-color: var(--color-secondary);
  background-color: var(--bg-surface);
}

form button[type="submit"] {
  background-color: var(--color-accent);
  color: var(--bg-surface);
  border: none;
  padding: 0.75rem 1.5rem;
  font-size: 1rem;
  font-weight: 600;
  border-radius: 0.375rem;
  cursor: pointer;
  margin-top: 0.5rem;
  width: max-content;
  transition: background-color 0.15s ease;
}

form button[type="submit"]:hover {
  background-color: var(--color-accent-hover);
}

main > div {
  overflow-x: auto;
  padding: 0;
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
  padding: 0.85rem;
  font-size: 0.85rem;
  text-align: left;
  vertical-align: middle;
  white-space: nowrap;
}

th {
  background-color: var(--color-secondary);
  color: var(--bg-surface);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.03em;
}

td {
  color: var(--text-primary);
  border-bottom: 1px solid var(--border-color);
  max-width: 160px;
  overflow: hidden;
  text-overflow: ellipsis;
}

tr:last-child td {
  border-bottom: none;
}

tr:hover td {
  background-color: var(--bg-dominant);
}

div[v-if="successMessage"] {
  background-color: rgba(22, 163, 74, 0.08);
  border-left: 4px solid #16a34a;
  color: #16a34a;
  padding: 0.75rem 1rem;
  border-radius: 0.25rem;
  margin-bottom: 1rem;
  font-size: 0.9rem;
  font-weight: 500;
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
