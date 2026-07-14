<template>
  <div>
    <div v-if="errorMessage">{{ errorMessage }}</div>
    <h2>Student Profile </h2>
    <form @submit.prevent="StudentProfile" v-if="!view && !update">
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
      <div>
        <label for="skills">My Skills</label>
        <input type="text" name="skills" id="skills" v-model="form.skills" required>
      </div>
      <button type="submit">Update Profile</button>
    </form>
    <div v-if="view">
      <ul>
        <li>My Student ID: {{ data.student_id}}</li>
        <li>Name: {{ data.student_name }}</li>
        <li>Email: {{ data.student_email }}</li>
        <li>Department: {{ data.department }}</li>
        <li>CGPA: {{ data.cgpa }}</li>
        <li>Year of Graduation: {{ data.yog }}</li>
        <li>Skills: {{ data.skills }}</li>
        <button @click="update=true">Update Profile</button>
      </ul>
    </div>
    <div v-if="update">
      <form @submit.prevent="UpdateProfile">
        <div>
        <label for="dept">Department</label>
        <input type="text" name="dept" id="dept" v-model="update_form.dept">
      </div>
        <div>
        <label for="cgpa">CGPA</label>
        <input type="number" step="0.01" min="0" max="10" name="cgpa" id="cgpa" v-model="update_form.cgpa" >
      </div>
      <div>
        <label for="skills">My Skills</label>
        <input type="text" name="skills" id="skills" v-model="update_form.skills" >
      </div>
      <div>
        <label for="yog">Year of Graduation</label>
        <input type="number" name="yog" id="yog" v-model="update_form.yog" >
      </div>
      <button type="submit">Update Profile</button>
      </form>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import { jwtDecode } from 'jwt-decode';

export default{
  name:'StudentProfile',
  emits:['profile-completed'],
  props:{
    view:{
      type:Boolean
    }
  },
  data(){
    return {
      form:{
        name:'',
        email:'',
        dept:'',
        cgpa:'',
        yog:'',
        skills:''
      },
      data:{},
      update:'',
      update_form:{
        dept:'',
        cgpa:'',
        yog:'',
        skills:''
      },
      errorMessage:''
    }
  },
  mounted(){
    if (this.view){
      this.ViewProfile()
    }
  },
  methods:{
    async StudentProfile(){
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
        localStorage.removeItem('access_token')
        this.$router.push('/')
      }catch(error){
        this.errorMessage = error.response?.data?.message
        console.log(error)
      }
    },
      async ViewProfile(){
        try{
          const token = localStorage.getItem('access_token')
          const claims = jwtDecode(token)
          const email = claims.sub
          const resp = await axios.get(`http://127.0.0.1:5000/api/student/view/${email}`,{
            headers:{
              Authorization:`Bearer ${token}`
            }
          })
          this.data = resp.data
        }catch(error){
          this.errorMessage = error.response?.data?.message
          console.log(error)
        }
    },
    async UpdateProfile(){
      try{
        const token = localStorage.getItem('access_token')
        const claims = jwtDecode(token)
        const email = claims.sub
        await axios.put(`http://127.0.0.1:5000/api/student/update/${email}`,this.update_form,{
            headers:{
              Authorization:`Bearer ${token}`
            }
          })
        this.$router.go(0);

      }catch(error){
        this.errorMessage = error.response?.data?.message
        console.log(error)
      }
    }
  }

}
</script>
