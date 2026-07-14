<template>
<div>
  <div v-if="errorMessage">{{ errorMessage }}</div>
  <form @submit.prevent="handleLogin">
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
        email:'',
        password:'',
        role: this.role
      },
      errorMessage:''
    }
  },
  methods:{
    async handleLogin(){
      try{
        const response = await axios.post('http://127.0.0.1:5000/api/login',this.form)
        const token = response.data.data.access_token
        localStorage.setItem('access_token',token)
        console.log("Login Response: ",response)
        this.$emit("LoggedIn")
      }catch(error){
        this.errorMessage = error.response?.data?.message
        console.log("Login failed: ",error.response?.data)
      }
    }
  }
}
</script>
