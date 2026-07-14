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
            <label for="yog">Year of Graduation</label>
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
            <td>Salary</td>
            <td>Skills Required</td>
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
