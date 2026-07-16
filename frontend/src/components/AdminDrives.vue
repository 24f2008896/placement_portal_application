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
        <th>Skills Required</th>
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
        <div v-if="drive.company_status!='approved'">
          <td>Company Rejected</td>
        </div>
        <div v-else-if="drive.drive_status=='closed'">
          <td>Drive Closed</td>
        </div>
        <div v-else>
        <td><button @click="update_drive(drive.drive_id,'approved')" v-if="drive.drive_status!='approved'">Approve</button>
        <button v-else @click="update_drive(drive.drive_id,'rejected')">Reject</button></td>
        </div>
      </tr>
      <tr v-if="data.length===0">
        <td colspan="8" style="text-align: center; color: #888; padding: 15px;">No Placement Drives of approved companies found</td>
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
<style scoped>
div {
  background-color: var(--bg-surface);
  padding: 1.5rem;
  border-radius: 0.5rem;
  overflow-x: auto;
}
table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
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
  white-space: nowrap;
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
  max-width: 200px;
  overflow: hidden;
  text-overflow: ellipsis;
}
tr:last-child td {
  border-bottom: none;
}
tr:hover td {
  background-color: var(--bg-dominant);
}
button {
  width: 100%;
  padding: 0.5rem 1rem;
  font-size: 0.85rem;
  font-weight: 600;
  border-radius: 0.375rem;
  border: none;
  cursor: pointer;
  color: var(--bg-surface);
  background-color: #16a34a;
  transition: opacity 0.2s ease;
}
button:hover {
  opacity: 0.9;
}
button:not([v-if]) {
  background-color: var(--color-danger);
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

