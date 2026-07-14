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
<style scoped>
div {
  background-color: var(--bg-surface);
  padding: 2rem;
  border-radius: 0.5rem;
  max-width: 600px;
  margin: 1.5rem auto;
  border: 1px solid var(--border-color);
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
}

h2 {
  color: var(--color-secondary);
  font-size: 1.6rem;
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

form input[type="text"],
form input[type="number"] {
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

ul {
  list-style-type: none;
  padding: 0;
  margin: 0 0 1.5rem 0;
  border: none;
}

li {
  padding: 0.85rem 0;
  color: var(--text-primary);
  border-bottom: 1px solid var(--border-color);
  font-size: 0.95rem;
  display: flex;
  justify-content: space-between;
}

li::before {
  font-weight: 600;
  color: var(--color-secondary);
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

li:nth-of-type(1)::before { content: "System Identifier"; }
li:nth-of-type(2)::before { content: "Legal Name"; }
li:nth-of-type(3)::before { content: "Email Identity"; }
li:nth-of-type(4)::before { content: "Academic Major"; }
li:nth-of-type(5)::before { content: "Cumulative CGPA"; }
li:nth-of-type(6)::before { content: "Graduation Cohort"; }
li:nth-of-type(7)::before { content: "Technical Toolkit"; }

div[v-if="view"] button {
  background-color: var(--color-secondary);
  color: var(--bg-surface);
  border: none;
  padding: 0.75rem 1.5rem;
  font-size: 1rem;
  font-weight: 600;
  border-radius: 0.375rem;
  cursor: pointer;
  width: 100%;
  margin-top: 1rem;
}

div[v-if="view"] button:hover {
  background-color: var(--color-secondary-hover);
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
