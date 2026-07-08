<template>
  <div>
    <table>
          <thead>
            <th>Drive ID</th>
            <th>Company ID</th>
            <th>Job Title</th>
            <th>Job Description</th>
            <th>Job Location</th>
            <th>Branch / Department</th>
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
        <td>{{ drive.required_cgpa }}</td>
        <td>{{ drive.required_graduation_year }}</td>
        <td>{{ drive.application_deadline }}</td>
        <td>{{ drive.drive_status }}</td>
        <td><button>Apply</button></td>
      </tr>
    </tbody>
    </table>
  </div>
</template>

<script>
import axios from 'axios';

export default{
  name:'StudentDrives',
  data(){
    return{
      data:[]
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
    }
  }
}
</script>
