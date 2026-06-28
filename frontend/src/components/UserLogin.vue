<template>
<div>
  <form @submit.prevent="handleLogin">
    <div>
      <label for="username">Username</label>
      <input type="text" name="username" id="username" v-model="form.username">
    </div>
    <div>
      <label for="email">Email</label>
      <input type="email" name="email" id="email" v-model="form.email">
    </div>
    <div>
      <label for="password">Password</label>
      <input type="password" name="password" id="password" v-model="form.password">
    </div>
    <button type="submit">Login</button>
  </form>
</div>
</template>

<script>
import axios from 'axios';
export default{
  name:'UserLogin',
  props:{
    role:{
      type:String,
      required:true
    }
  },
  emits:['LoggedIn'],
  data(){
    return{
      form:{
        username:'',
        email:'',
        password:'',
        role: this.role
      }
    }
  },
  methods:{
    async handleLogin(){
      try{
        const response = await axios.post('http://127.0.0.1:5000/api/login',this.form)
        const token = response.data.data.access_token
        const role = response.data.role
        localStorage.setItem('access_token',token)
        localStorage.setItem('user_role',role)
        console.log("Login Response: ",response)
        this.$emit("LoggedIn")
      }catch(error){
        console.log("Login failed: ",error.response?.data)
      }
    }
  }
}
</script>
