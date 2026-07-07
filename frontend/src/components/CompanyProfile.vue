<template>
  <div>
    <h2>Company Profile </h2>
    <form @submit.prevent="companyLogin">
      <div>
        <label for="name">Company Name</label>
        <input type="text" name="name" id="name" v-model="form.name" required>
      </div>
      <div>
        <label for="contact">HR Contact</label>
        <input type="tel" name="contact" id="contact" v-model="form.contact" required>
      </div>
      <div>
        <label for="website">Company Website</label>
        <input type="text" name="website" id="website" v-model="form.website" required>
      </div>
      <button type="submit">Register Profile</button>
    </form>
  </div>
</template>

<script>
import axios from 'axios';
import { jwtDecode } from 'jwt-decode';

export default{
  name:'CompanyProfile',
  emits:['profile-completed'],
  data(){
    return {
      form:{
        name:'',
        contact:'',
        website:'',
        email:''
      }
    }
  },
  methods:{
    async companyLogin(){
      try{
        const token = localStorage.getItem('access_token')
        const claims = jwtDecode(token)
        this.form.email=claims.sub
        const resp = await axios.post('http://127.0.0.1:5000/api/company/profile',this.form,{
          headers:{
            Authorization: `Bearer ${token}`
          }
        })
        console.log('Profile Registration successfull ',resp)
        this.$emit('profile-completed')
        this.$router.push('/')
      }catch(error){
        console.log(error)
      }
    }
  }

}
</script>
