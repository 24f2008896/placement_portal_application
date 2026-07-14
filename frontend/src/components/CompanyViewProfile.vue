<template>
  <div>
    <div v-if="errorMessage">{{ errorMessage }}</div>
      <ul>
        <li>{{ data.student_id}}</li>
        <li>{{ data.student_name }}</li>
        <li>{{ data.student_email }}</li>
        <li>{{ data.department }}</li>
        <li>{{ data.cgpa }}</li>
        <li>{{ data.yog }}</li>
        <li>{{ data.skills }}</li>
        <button @click="$emit('close')">Close</button>
      </ul>
  </div>
</template>

<script>
import axios from 'axios';

  export default{
    name:'CompanyViewProfile',
    props:{
      id:{
        type:Number,
        required:true
      }
    },
    emits:['close'],
    data(){
      return {
        data:{},
        errorMessage:''
      }
    },
    watch:{
      id:{
        immediate:true,
        handler(){
          this.getProfile()
        }
      }
    },
    methods:{
      async getProfile(){
        try{
          const token = localStorage.getItem('access_token')
          const resp = await axios.get(`http://127.0.0.1:5000/api/company/view/${this.id}`,{
            headers:{
              Authorization:`Bearer ${token}`,
            }
          })
          this.data = resp.data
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
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background-color: rgba(33, 37, 41, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
  padding: 1rem;
}

ul {
  background-color: var(--bg-surface);
  padding: 2.5rem;
  border-radius: 0.5rem;
  box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.1), 0 8px 10px -6px rgba(0, 0, 0, 0.1);
  max-width: 450px;
  width: 100%;
  list-style-type: none;
  margin: 0;
  border: 1px solid var(--border-color);
}

li {
  padding: 0.75rem 0;
  color: var(--text-primary);
  border-bottom: 1px solid var(--border-color);
  font-size: 0.95rem;
  display: flex;
  justify-content: space-between;
}

li::before {
  font-weight: 600;
  color: var(--color-secondary);
  text-transform: uppercase;
  font-size: 0.8rem;
  letter-spacing: 0.05em;
}

li:nth-child(1)::before { content: "Student ID"; }
li:nth-child(2)::before { content: "Full Name"; }
li:nth-child(3)::before { content: "Email Address"; }
li:nth-child(4)::before { content: "Department"; }
li:nth-child(5)::before { content: "Current CGPA"; }
li:nth-child(6)::before { content: "Graduation Year"; }
li:nth-child(7)::before { content: "Key Skills"; }

button {
  background-color: var(--color-secondary);
  color: var(--bg-surface);
  border: none;
  padding: 0.75rem 1.5rem;
  font-size: 1rem;
  font-weight: 600;
  border-radius: 0.375rem;
  cursor: pointer;
  width: 100%;
  margin-top: 1.5rem;
  transition: background-color 0.15s ease;
}

button:hover {
  background-color: var(--color-secondary-hover);
}

div[v-if="errorMessage"] {
  background-color: rgba(220, 38, 38, 0.08);
  border-left: 4px solid var(--color-danger);
  color: var(--color-danger);
  padding: 0.75rem 1rem;
  border-radius: 0.25rem;
  margin-bottom: 1rem;
  font-size: 0.9rem;
  font-weight: 500;
  position: static;
  width: auto;
  height: auto;
}
</style>
