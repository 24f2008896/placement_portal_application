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
  margin-top: 1rem;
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
}

th {
  background-color: var(--color-secondary);
  color: var(--bg-surface);
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  white-space: nowrap;
}

td {
  color: var(--text-primary);
  border-bottom: 1px solid var(--border-color);
}

tr:last-child td {
  border-bottom: none;
}

tr:hover td {
  background-color: var(--bg-dominant);
}

table label {
  display: block;
  font-size: 0.75rem;
  font-weight: 600;
  color: var(--text-muted);
  margin-bottom: 0.25rem;
  text-transform: uppercase;
}

table input[type="date"],
table input[type="datetime-local"],
table input[type="text"] {
  width: 100%;
  padding: 0.5rem;
  font-size: 0.85rem;
  border: 1px solid var(--border-color);
  border-radius: 0.375rem;
  background-color: var(--bg-dominant);
  color: var(--text-primary);
  box-sizing: border-box;
  margin-bottom: 0.5rem;
}

table input:focus {
  outline: none;
  border-color: var(--color-secondary);
  background-color: var(--bg-surface);
}

table button {
  width: 100%;
  padding: 0.5rem 1rem;
  font-size: 0.85rem;
  font-weight: 600;
  border-radius: 0.375rem;
  border: none;
  cursor: pointer;
  color: var(--bg-surface);
  transition: background-color 0.15s ease;
}

td:nth-of-type(6) button {
  background-color: var(--color-secondary);
}

td:nth-of-type(6) button:hover {
  background-color: var(--color-secondary-hover);
}

td:nth-of-type(7) button {
  background-color: #16a34a;
}

td:nth-of-type(7) button:hover {
  background-color: #15803d;
}

td:nth-of-type(8) button {
  background-color: var(--color-danger);
}

td:nth-of-type(8) button:hover {
  background-color: var(--color-danger-hover);
}

div[v-if="errorMessage"] {
  background-color: rgba(220, 38, 38, 0.08);
  border-left: 4px solid var(--color-danger);
  color: var(--color-danger);
  padding: 0.75rem 1rem;
  border-radius: 0.25rem;
  margin-bottom: 1rem;
  font-size: 0.9rem;
  font-weight: 500;
}
</style>
