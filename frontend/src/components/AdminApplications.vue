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
