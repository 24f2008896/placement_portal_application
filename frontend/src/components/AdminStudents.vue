<template>
  <div>
    <div v-if="errorMessage">{{ errorMessage }}</div>
     <input type="text" placeholder="Search by Student Name, ID or Email" v-model="search_query" @keyup.enter="handleSearch">
    <button @click="handleSearch">Search</button>
    <button @click="clearSearch" v-if="isSearched" style="margin-left: 5px;">Clear</button>
    <table>
      <thead>
        <tr>
        <th>Student ID</th>
        <th>Student Name</th>
        <th>Student Email</th>
        <th>Department</th>
        <th>CGPA</th>
        <th>Year Of Graduation</th>
        <th>Skills</th>
        <th>Student status</th>
        <th>Actions</th>
        </tr>
      </thead>
      <tbody>
      <tr v-for="student in data" :key="student.student_id">
        <td> {{ student.student_id }}</td>
        <td> {{ student.student_name }}</td>
        <td>{{ student.student_email }}</td>
        <td> {{ student.department }}</td>
        <td> {{ student.cgpa }}</td>
        <td> {{ student.year_of_graduation }}</td>
        <td>{{ student.skills }}</td>
        <td> {{ student.student_status }}</td>
        <td v-if="student.student_status!='blacklisted'"><button @click="update(student.student_id,'blacklisted')">Blacklist</button></td>
        <td v-else> <button @click="update(student.student_id,'active')">Activate</button></td>
      </tr>
      <tr v-if="data.length===0">
        <td colspan="8" style="text-align: center; color: #888; padding: 15px;">No Students found</td>
      </tr>
      </tbody>

    </table>
  </div>
</template>
<script>
import axios from 'axios';
export default{
  name:'AdminStudents',
  mounted(){
    this.get_students()
  },
  data(){
    return{
      data:[],
      search_query:'',
      isSearched:false,
      errorMessage:''
    }
  },
  methods:{
    async get_students(){
      try{
        const token = localStorage.getItem('access_token')
        const resp = await axios.get('http://127.0.0.1:5000/api/admin/students/get',{
          headers:{
            Authorization:`Bearer ${token}`
          }}
          )
          this.data = resp.data
        }catch(error){
          this.errorMessage = error.response?.data?.message
          console.log(error)}

    },
    async update(s_id,a){
      try{
        const token = localStorage.getItem('access_token')
        await axios.put(`http://127.0.0.1:5000/api/admin/update/student/${s_id}/${a}`,{},{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.get_students()
        }catch(error){
          this.errorMessage = error.response?.data?.message
          console.log(error)}

    },
    async handleSearch(){
      try{
        const token = localStorage.getItem('access_token')
        const resp = await axios.get(`http://127.0.0.1:5000/api/admin/search/student/${this.search_query}`,{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.data=resp.data
        this.isSearched=true
      }catch(error){
        this.errorMessage = error.response?.data?.message
        console.log(error)
      }
    },
    clearSearch(){
      this.search_query=''
      this.isSearched=false
      this.get_students()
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
input[type="text"] {
  padding: 0.65rem 1rem;
  font-size: 0.95rem;
  border: 1px solid var(--border-color);
  border-radius: 0.375rem;
  background-color: var(--bg-dominant);
  color: var(--text-primary);
  min-width: 300px;
  margin-right: 0.75rem;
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
  margin-top: 1.5rem;
  background-color: var(--bg-surface);
  border: 1px solid var(--border-color);
  border-radius: 0.5rem;
  overflow: hidden;
}
th, td {
  padding: 1rem;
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
button {
  padding: 0.65rem 1.25rem;
  font-size: 0.9rem;
  font-weight: 600;
  border-radius: 0.375rem;
  border: none;
  cursor: pointer;
  background-color: var(--color-accent);
  color: var(--bg-surface);
  transition: background-color 0.2s ease;
}
button:hover {
  background-color: var(--color-accent-hover);
}
button[v-if="isSearched"] {
  background-color: transparent;
  color: var(--text-muted);
  border: 1px solid var(--border-color);
}
button[v-if="isSearched"]:hover {
  background-color: var(--bg-dominant);
  color: var(--text-primary);
}
td button {
  padding: 0.5rem 1rem;
  font-size: 0.85rem;
  width: 100%;
}
td[v-if] button {
  background-color: var(--color-danger);
}
td[v-if] button:hover {
  background-color: var(--color-danger-hover);
}
td[v-else] button {
  background-color: #16a34a;
}
td[v-else] button:hover {
  background-color: #15803d;
}
div[v-if="errorMessage"] {
  background-color: rgba(220, 38, 38, 0.08);
  border-left: 4px solid var(--color-danger);
  color: var(--color-danger);
  padding: 1rem;
  border-radius: 0.375rem;
  margin-bottom: 1.5rem;
  font-weight: 500;
}
</style>

