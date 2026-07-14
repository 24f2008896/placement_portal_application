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
