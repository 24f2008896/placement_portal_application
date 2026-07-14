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
<style scoped>
div {
  background-color: var(--bg-surface);
  padding: 2.5rem;
  border-radius: 0.5rem;
  max-width: 420px;
  margin: 3rem auto;
  border: 1px solid var(--border-color);
  box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05);
}

form {
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
}

form div {
  padding: 0;
  border: none;
  box-shadow: none;
  max-width: 100%;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 0.35rem;
}

form label {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--text-primary);
}

form input[type="email"],
form input[type="password"] {
  padding: 0.65rem 0.85rem;
  font-size: 0.95rem;
  border: 1px solid var(--border-color);
  border-radius: 0.375rem;
  background-color: var(--bg-dominant);
  color: var(--text-primary);
  width: 100%;
  box-sizing: border-box;
}

form input:focus {
  outline: none;
  border-color: var(--color-secondary);
  background-color: var(--bg-surface);
}

form button[type="submit"] {
  background-color: var(--color-accent);
  color: var(--bg-surface);
  border: none;
  padding: 0.75rem 1.5rem;
  font-size: 1rem;
  font-weight: 600;
  border-radius: 0.375rem;
  cursor: pointer;
  width: 100%;
  margin-top: 0.5rem;
}

form button[type="submit"]:hover {
  background-color: var(--color-accent-hover);
}

div[v-if="errorMessage"] {
  background-color: rgba(220, 38, 38, 0.08);
  border-left: 4px solid var(--color-danger);
  color: var(--color-danger);
  padding: 0.75rem 1rem;
  border-radius: 0.25rem;
  margin-bottom: 1.25rem;
  font-size: 0.9rem;
  font-weight: 500;
  max-width: 100%;
}
</style>
