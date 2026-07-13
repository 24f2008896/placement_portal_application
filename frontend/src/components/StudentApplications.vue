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
        <td v-if="appl.application_status=='selected'"></td>
        <td v-else>Not Selected yet</td>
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
        this.errorMessage=error.response.data.message
        console.log(error)
      }
    }
  }
}
</script>
