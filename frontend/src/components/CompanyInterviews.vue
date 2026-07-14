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
            <th colspan="3">Actions</th>
          </thead>
      <tbody>
      <tr v-for="appl in data" :key="appl.application_id">
        <td>{{ appl.application_id }}</td>
        <td>{{ appl.student_name }}</td>
        <td>{{ appl.application_date }}</td>
        <td>{{ appl.application_status }}</td>
        <td>{{ appl.feedback }}</td>
        <td>
          <label for="interview">Schedule Interview</label>
          <input type="datetime-local" id="interview" v-model="form[appl.application_id].time" placeholder="Please enter Date and Time">
          <button type="submit" @click="Schedule(appl.student_email,appl.application_id)">Schedule</button>
        </td>
         <td>
          <label for="joining_date">Joining Date</label>
          <input type="date" id="joining_date" v-model="form[appl.application_id].joining_date">
          <button @click="UpdateAppl(appl.application_id,'selected')">Select</button>
         </td>
         <td>
          <label for="feedback"></label>
          <input type="text" id="feedback" v-model="form[appl.application_id].feedback">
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
      form:{},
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
        const newForm = {};
        this.data.forEach(appl => {
          newForm[appl.application_id] = {
            time: '',
            joining_date: '',
            feedback: ''
          };
        });
        this.form = newForm
      }catch(error){
        console.log(error)
      }
    },
    async UpdateAppl(id,a){
      try{
        const token = localStorage.getItem('access_token')
        await axios.put(`http://127.0.0.1:5000/api/company/update/application/${id}/${a}`,this.form[id],{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.getDrives()
      }catch(error){
        this.errorMessage = error.response?.data?.message
        console.log(error)
      }
    },
    async Schedule(email,a){
      try{
        const token = localStorage.getItem('access_token')
        await axios.post(`http://127.0.0.1:5000/api/company/interview/${email}/${a}`,this.form[a],{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.getDrives()
      }catch(error){
        this.errorMessage = error.response?.data?.message
        console.log(error)
      }

    }
  }
}
</script>
