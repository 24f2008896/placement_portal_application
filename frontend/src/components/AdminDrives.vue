<template>
  <div>
    <div v-if="errorMessage">{{ errorMessage }}</div>
    <table>
      <thead>
        <tr>
        <th>Drive ID</th>
        <th>Company</th>
        <th>Job Title</th>
        <th>Job Description</th>
        <th>Job Location</th>
        <th>Branch</th>
        <th>Salary</th>
        <td>Skills Required</td>
        <th>Required CGPA</th>
        <th>Required Year of Graduation</th>
        <th>Application Deadline</th>
        <th>Placement Drive Status</th>
        <th>Update Status</th>
        </tr>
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
        <td><button @click="update_drive(drive.drive_id,'approved')" v-if="drive.drive_status!='approved'">Approve</button>
        <button v-else @click="update_drive(drive.drive_id,'rejected')">Reject</button></td>
      </tr>
      <tr v-if="data.length===0">
        <td colspan="8" style="text-align: center; color: #888; padding: 15px;">No Placement Drives found</td>
      </tr>
      </tbody>

    </table>
  </div>
</template>
<script>
import axios from 'axios';
export default{
  name:'AdminDrives',
  mounted(){
    this.get_drives()
  },
  data(){
    return{
      data:[],
      errorMessage:''
    }
  },
  methods:{
    async get_drives(){
      try{
        const token = localStorage.getItem('access_token')
      const resp = await axios.get('http://127.0.0.1:5000/api/admin/drives/get',{
        headers:{
          Authorization:`Bearer ${token}`
        }}
        )
        this.data = resp.data
      }catch(error){
        this.errorMessage = error.response?.data?.message
        console.log(error)}

    },
    async update_drive(d_id,a){
      try{
        const token = localStorage.getItem('access_token')
      await axios.put(`http://127.0.0.1:5000/api/admin/update/drive/${d_id}/${a}`,{},{
        headers:{
          Authorization:`Bearer ${token}`
        }
      })
      this.get_drives()
      }catch(error){
        this.errorMessage = error.response?.data?.message
        console.log(error)}
    }

  }
}
</script>
