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
