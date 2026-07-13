<template>
  <div>
    <div v-if="errorMessage">{{ errorMessage }}</div>
    <table>
          <thead>
            <th>Application ID</th>
            <th>Student Name</th>
            <th>Application Date</th>
            <th>Application Status</th>
            <th>Current Feedback</th>
            <th colspan="2">Actions</th>
          </thead>
      <tbody>
      <tr v-for="appl in data" :key="appl.application_id">
        <td>{{ appl.application_id }}</td>
        <td>{{ appl.student_name }}</td>
        <td>{{ appl.application_date }}</td>
        <td>{{ appl.application_status }}</td>
        <td>{{ appl.feedback }}</td>
        <td>
          <button @click="view=appl.student_id">View Student Profile</button>
          <button @click="UpdateAppl(appl.application_id,'shortlisted')">Shortlist</button>
         </td>
         <td>
          <label for="feedback"></label>
          <input type="text" id="feedback" v-model="form.feedback">
          <button @click="UpdateAppl(appl.application_id,'rejected')">Reject with feedback</button>
         </td>
      </tr>
      <tr v-if="data.length===0">
        <td colspan="7" style="text-align: center; color: #888; padding: 15px;">No Applications found</td>
      </tr>
    </tbody>
    </table>
    <div v-if="view">
      <CompanyViewProfile :id="view" @close="view=null"/>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import CompanyViewProfile from './CompanyViewProfile.vue';

export default{
  name:'CompanyApplications',
  components:{CompanyViewProfile},
  data(){
    return{
      data:[],
      view:null,
      form:{
        feedback:''
      },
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
        const resp = await axios.get('http://127.0.0.1:5000/api/company/get/applications',{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.data = resp.data
      }catch(error){
        this.errorMessage=error.response.data.message
        console.log(error)
      }
    },
    async UpdateAppl(id,a){
      try{
        const token = localStorage.getItem('access_token')
        await axios.put(`http://127.0.0.1:5000/${id}/${a}`,this.form,{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.getDrives()
      }catch(error){
        this.errorMessage=error.response.data.message
        console.log(error)
      }
    }
  }
}
</script>
