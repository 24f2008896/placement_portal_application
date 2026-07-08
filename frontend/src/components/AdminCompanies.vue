<template>
  <div>
    <table>
      <thead>
        <tr>
        <th>Company ID</th>
        <th>Company Name</th>
        <th>Company Email</th>
        <th>HR Contact</th>
        <th>Website</th>
        <th>Company Status</th>
        <th>Actions</th>
        </tr>
      </thead>
      <tbody>
      <tr v-for="company in data" :key="company.company_id">
        <td> {{ company.company_id }}</td>
        <td> {{ company.company_name }}</td>
        <td>{{ company.company_email }}</td>
        <td> {{ company.hr_contact }}</td>
        <td> {{ company.website}}</td>
        <td> {{ company.company_status }}</td>
        <td><button @click="approve(company.company_id)">Approve</button>
        <button @click="blacklist(company.company_id)">Blacklist</button></td>
      </tr>
      </tbody>

    </table>
  </div>
</template>
<script>
import axios from 'axios';
export default{
  name:'AdminCompany',
  mounted(){
    this.get_company()
  },
  data(){
    return{
      data:[]
    }
  },
  methods:{
    async get_company(){
      const token = localStorage.getItem('access_token')
      const resp = await axios.get('http://127.0.0.1:5000/api/admin/companies/get',{
        headers:{
          Authorization:`Bearer ${token}`
        }}
        )
        this.data = resp.data
    },
    async approve(c_id){
      try{
        const token = localStorage.getItem('access_token')
        await axios.put(`http://127.0.0.1:5000/api/admin/update/company_status/${c_id}/approve`,{},{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.get_company()
      }catch(error){
        console.log(error)
      }
    },
    async blacklist(c_id){
      try{
        const token = localStorage.getItem('access_token')
        await axios.put(`http://127.0.0.1:5000/api/admin/update/company_status/${c_id}/blacklist`,{},{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.get_company()
      }catch(error){
        console.log(error)
      }
    }
  }
}
</script>
