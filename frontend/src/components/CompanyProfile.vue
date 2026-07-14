<template>
  <div>
    <h2>Company Profile </h2>
    <div v-if="errorMessage">{{ errorMessage }}</div>
    <form @submit.prevent="companyLogin">
      <div>
        <label for="name">Company Name</label>
        <input type="text" name="name" id="name" v-model="form.name" required>
      </div>
      <div>
        <label for="industry">Company Industry</label>
        <input type="text" name="industry" id="industry" v-model="form.industry" required>
      </div>
      <div>
        <label for="location">Company Location</label>
        <input type="text" name="location" id="location" v-model="form.location" required>
      </div>
      <div>
        <label for="contact">HR Contact</label>
        <input type="tel"  minlength="10" maxlength="10" id="contact" v-model="form.contact" required>
      </div>
      <div>
        <label for="website">Company Website</label>
        <input type="text" name="website" id="website" v-model="form.website" required>
      </div>
      <button type="submit" >Register Profile</button>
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
        industry:'',
        location:'',
        website:'',
        email:''
      },
      errorMessage:''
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
        localStorage.removeItem('access_token')
        this.$router.push('/')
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
  padding: 2rem;
  border-radius: 0.5rem;
  max-width: 550px;
  margin: 2rem auto;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
  border: 1px solid var(--border-color);
}

h2 {
  color: var(--color-secondary);
  font-size: 1.5rem;
  font-weight: 700;
  margin-bottom: 1.5rem;
  border-bottom: 2px solid var(--border-color);
  padding-bottom: 0.5rem;
}

form {
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
}

form div {
  padding: 0;
  box-shadow: none;
  background-color: transparent;
  display: flex;
  flex-direction: column;
  gap: 0.35rem;
  margin: 0;
}

form label {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--text-primary);
}

form input[type="text"],
form input[type="tel"] {
  padding: 0.65rem 0.85rem;
  font-size: 0.95rem;
  border: 1px solid var(--border-color);
  border-radius: 0.375rem;
  background-color: var(--bg-dominant);
  color: var(--text-primary);
  width: 100%;
  box-sizing: border-box;
  transition: border-color 0.15s, background-color 0.15s;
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
  margin-top: 0.5rem;
  width: 100%;
  transition: background-color 0.15s ease;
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
}
</style>
