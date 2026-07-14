<template>
<div>
  <div v-if="errorMessage">{{ errorMessage }}</div>
  <form @submit.prevent="handleRegister">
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
    <button type="submit">Register</button>
  </form>

</div>
</template>

<script>
import axios from 'axios';
export default{
  name:'UserRegister',
  props:{
    role:{
      type:String,
      required:true
    }
  },
  emits:['registered'],
  data(){
    return{
      form:{
        username:'',
        email:'',
        password:'',
        role:this.role
      },
      errorMessage:''
    }
  },
  methods:{
    async handleRegister(){
      try{
        await axios.post('http://127.0.0.1:5000/api/register',this.form)
        this.$emit('registered')
      }catch(error){
        this.errorMessage = error.response?.data?.message
        console.log('Registration failed: ',error)
      }
    }
  }
}
</script>
