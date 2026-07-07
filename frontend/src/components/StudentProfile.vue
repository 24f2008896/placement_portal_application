<template>
  <div>
    <h2>Student Profile </h2>
    <form @submit.prevent="companyLogin">
      <div>
        <label for="name">Student Name</label>
        <input type="text" name="name" id="name" v-model="form.name" required>
      </div>
      <div>
        <label for="dept">Department</label>
        <input type="text" name="dept" id="dept" v-model="form.dept" required>
      </div>
      <div>
        <label for="cgpa">CGPA</label>
        <input type="number" step="0.01" min="0" max="10" name="cgpa" id="cgpa" v-model="form.cgpa" required>
      </div>
      <div>
        <label for="yog">Year of Graduation</label>
        <input type="number" name="yog" id="yog" v-model="form.yog" required>
      </div>
      <button type="submit">Register Profile</button>
    </form>
  </div>
</template>

<script>
import axios from 'axios';
import { jwtDecode } from 'jwt-decode';

export default{
  name:'StudentProfile',
  emits:['profile-completed'],
  data(){
    return {
      form:{
        name:'',
        email:'',
        dept:'',
        cgpa:'',
        yog:''
      }
    }
  },
  methods:{
    async companyLogin(){
      try{
        const token = localStorage.getItem('access_token')
        const claims = jwtDecode(token)
        this.form.email=claims.sub
        const resp = await axios.post('http://127.0.0.1:5000/api/student/profile',this.form,{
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
