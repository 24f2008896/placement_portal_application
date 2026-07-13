<template>
  <div>
    <div v-if="errorMessage">{{ errorMessage }}</div>
    <table>
          <thead>
            <th>Application ID</th>
            <th>Student Name</th>
            <th>Application Date</th>
            <th>Application Status</th>
            <th>Application Feedback</th>
            <th>Actions</th>
            <th colspan="2">Result</th>
          </thead>
      <tbody>
      <tr v-for="appl in data" :key="appl.application_id">
        <td>{{ appl.application_id }}</td>
        <td>{{ appl.student_name }}</td>
        <td>{{ appl.application_date }}</td>
        <td>{{ appl.application_status }}</td>
        <td>{{ appl.feedback }}</td>
        <td>
          <button>View Student Profile</button>
          <label for="interview">Schedule Interview</label>
          <input type="datetime" id="interview" v-model="interview">
          <button type="submit">Schedule</button>
        </td>
         <td>
          <label for="joining_date">Joining Date</label>
          <input type="date" id="joining_date" v-model="form.joining_date">
          <button @click="UpdateAppl(appl.application_id,'selected')">Select</button>
         </td>
         <td>
          <label for="feedback"></label>
          <input type="text" id="feedback" v-model="form.feedback">
          <button @click="UpdateAppl(appl.application_id,'rejected')">Reject</button>
         </td>
      </tr>
      <tr v-if="data.length===0">
        <td colspan="8" style="text-align: center; color: #888; padding: 15px;">No Shortlisted Applications found</td>
      </tr>
    </tbody>
    </table>
  </div>
</template>

<script>
import axios from 'axios';

export default{
  name:'CompanyInterviews',
  data(){
    return{
      data:[],
      interview:'',
      form:{
        joining_date:'',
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
        const resp = await axios.get('http://127.0.0.1:5000/api/company/get/interviews',{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.data = resp.data
      }catch(error){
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
        console.log(error)
      }
    }
  }
}
</script>
